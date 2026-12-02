"""OQ step definitions for every feature under system/features/.

Each Gherkin scenario is a Ketryx Test Case (git-based item); the cucumber JSON this suite
produces is reported to Ketryx by CI as automated test executions.
"""
import json
import os
from datetime import datetime

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from csa import audit as audit_mod
from csa import classifier, dayzero, detection, ingestion, intake, redaction, review

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
scenarios(os.path.join(ROOT, "system", "features"))


@pytest.fixture
def ctx():
    return {}


def _dt(s):
    return datetime.fromisoformat(s)


# --- ingestion / redaction ----------------------------------------------------------------
@given(parsers.parse('a "{channel}" transcript from programme "{program}" received at "{ts}" reading "{text}"'))
def transcript(ctx, channel, program, ts, text):
    ctx.update(channel=channel, program=program, ts=_dt(ts), text=text)


@when("the interaction is ingested")
def do_ingest(ctx):
    ctx["interaction"] = ingestion.ingest(ctx["text"], ctx["channel"], ctx["program"], ctx["ts"], "VENDOR-REF-1")


@then("the interaction carries the SHA-256 hash of the original text")
def has_hash(ctx):
    assert ctx["interaction"].hash == ingestion.sha256(ctx["text"])
    assert len(ctx["interaction"].hash) == 64


@then("integrity verification passes")
def verify_ok(ctx):
    assert ctx["interaction"].verify()


@when("the stored text is altered after ingestion")
def tamper(ctx):
    ctx["interaction"].text = ctx["interaction"].text.replace("rash", "cough")


@then("integrity verification fails")
def verify_fails(ctx):
    with pytest.raises(ingestion.IntegrityError):
        ctx["interaction"].verify()


@when("the transcript is redacted")
def do_redact(ctx):
    ctx["vault"] = redaction.Vault()
    ctx["redacted"] = redaction.redact(ctx["interaction"].text, ctx["interaction"].id, ctx["vault"])


@then(parsers.parse('the redacted text does not contain "{s}"'))
def not_contains(ctx, s):
    assert s not in ctx["redacted"]


@then(parsers.parse('a "{role}" can read the reporter phone "{phone}" from the vault'))
def vault_ok(ctx, role, phone):
    assert ctx["vault"].read(ctx["interaction"].id, role)["phone"] == phone


@then(parsers.parse('a "{role}" cannot read the vault'))
def vault_denied(ctx, role):
    with pytest.raises(redaction.AccessDenied):
        ctx["vault"].read(ctx["interaction"].id, role)


# --- detection / classification -----------------------------------------------------------
@given(parsers.parse('the redacted text "{text}"'))
def redacted_text(ctx, text):
    ctx["redacted"] = text


@when("the ICSR criteria are detected")
def do_detect(ctx):
    ctx["det"] = detection.detect(ctx["redacted"])


@then(parsers.parse('the "{crit}" criterion is detected with an evidence span'))
def crit_ok(ctx, crit):
    span = ctx["det"]["criteria"][crit]
    assert span is not None
    assert ctx["redacted"][span.start:span.end] == span.text


@then(parsers.parse('the "{crit}" criterion is not detected'))
def crit_missing(ctx, crit):
    assert ctx["det"]["criteria"][crit] is None


@then("the interaction is flagged as potentially valid")
def valid(ctx):
    assert ctx["det"]["potentially_valid"] is True


@then("the interaction is not flagged as potentially valid")
def not_valid(ctx):
    assert ctx["det"]["potentially_valid"] is False


@when("the interaction is classified")
def do_classify(ctx):
    ctx["labels"] = classifier.classify(ctx["redacted"])
    ctx["ss"] = classifier.special_situations(ctx["redacted"])


@then(parsers.parse('the classifications include "{label}"'))
def has_label(ctx, label):
    assert label in ctx["labels"]


@then(parsers.parse('the classifications do not include "{label}"'))
def lacks_label(ctx, label):
    assert label not in ctx["labels"]


@then(parsers.parse('the special situations include "{ss}"'))
def has_ss(ctx, ss):
    assert ss in ctx["ss"]


# --- Day 0 ----------------------------------------------------------------------------------
@given(parsers.parse('an interaction received at "{ts}"'))
def received(ctx, ts):
    ctx["ts"] = _dt(ts)


@when(parsers.parse('the reporting clock is computed at "{ts}"'))
def clock(ctx, ts):
    ctx["clock"] = dayzero.compute(ctx["ts"], _dt(ts))


@then(parsers.parse('Day 0 is "{d}"'))
def d0(ctx, d):
    assert ctx["clock"].day_zero.isoformat() == d


@then(parsers.parse('the serious-case due date is "{d}"'))
def due15(ctx, d):
    assert ctx["clock"].due_serious.isoformat() == d


@then(parsers.parse('the non-serious-case due date is "{d}"'))
def due90(ctx, d):
    assert ctx["clock"].due_non_serious.isoformat() == d


# --- intake form ----------------------------------------------------------------------------
@when("the intake form is populated")
def do_populate(ctx):
    vault = redaction.Vault()
    red = redaction.redact(ctx["interaction"].text, ctx["interaction"].id, vault)
    ctx["redacted"] = red
    ctx["form"] = intake.populate(red, ctx["interaction"])


@then(parsers.parse('the form field "{name}" is empty and listed as unsourced'))
def unsourced(ctx, name):
    assert name not in ctx["form"].fields
    assert name in ctx["form"].unsourced_fields


@then(parsers.parse('the form field "{name}" has the value "{value}" with a source span'))
def sourced(ctx, name, value):
    fv = ctx["form"].fields[name]
    assert fv.value == value
    s, e = fv.source_span
    assert ctx["redacted"][s:e] == value


@then(parsers.parse('the form field "{name}" has the value "{value}"'))
def plain_value(ctx, name, value):
    assert ctx["form"].fields[name].value == value


# --- review / e-signature / audit -----------------------------------------------------------
@given(parsers.parse('a detected case "{case_id}" in the review queue'))
def queued(ctx, case_id):
    ctx.setdefault("audit", audit_mod.AuditTrail())
    ctx.setdefault("queue", review.ReviewQueue(ctx["audit"]))
    ctx["queue"].enqueue(review.Case(case_id, {"classification": "Adverse Event"}, detection.MODEL_VERSION))


@when(parsers.parse('export of "{case_id}" is attempted'))
def try_export(ctx, case_id):
    try:
        ctx["export"] = ctx["queue"].export(case_id)
        ctx["export_error"] = None
    except review.SignatureRequired as e:
        ctx["export"], ctx["export_error"] = None, e


@then("the export is refused because no signature is present")
def export_refused(ctx):
    assert ctx["export"] is None and isinstance(ctx["export_error"], review.SignatureRequired)


@when(parsers.parse('"{user}" signs "{case_id}" with meaning "{meaning}"'))
def do_sign(ctx, user, case_id, meaning):
    ctx["queue"].sign(case_id, user, password_ok=True, meaning=meaning)


@then(parsers.parse('the export succeeds with signature meaning "{meaning}" by "{user}"'))
def export_ok(ctx, meaning, user):
    sig = ctx["export"]["signature"]
    assert sig["meaning"] == meaning and sig["user"] == user and sig["signed_at"].tzinfo is not None


@when(parsers.parse('"{user}" overrides "{field}" on "{case_id}" to "{value}" without a reason'))
def override_no_reason(ctx, user, field, case_id, value):
    try:
        ctx["queue"].override(case_id, user, field, value, "")
        ctx["override_error"] = None
    except review.ReasonRequired as e:
        ctx["override_error"] = e


@then("the override is refused")
def override_refused(ctx):
    assert isinstance(ctx["override_error"], review.ReasonRequired)


@when(parsers.parse('"{user}" overrides "{field}" on "{case_id}" to "{value}" with reason "{reason}"'))
def override_reason(ctx, user, field, case_id, value, reason):
    ctx["queue"].override(case_id, user, field, value, reason)


@then(parsers.parse('the audit trail contains an override entry with the reason "{reason}"'))
def audit_has_override(ctx, reason):
    hits = [e for e in ctx["audit"].entries if e["action"].startswith("override:") and e["reason"] == reason]
    assert hits and hits[0]["model_version"] == detection.MODEL_VERSION


@given("an empty audit trail")
def empty_audit(ctx):
    ctx["audit"] = audit_mod.AuditTrail()


@when(parsers.parse('user "{user}" records action "{action}" changing "{old}" to "{new}" with model "{model}"'))
def record(ctx, user, action, old, new, model):
    ctx["audit"].record(user, action, old, new, model)


@then("every audit entry has a user, a UTC timestamp and the model version")
def entries_complete(ctx):
    for e in ctx["audit"].entries:
        assert e["user"] and e["ts"].endswith("+00:00") and e["model_version"]


@then("the audit chain verifies")
def chain_ok(ctx):
    assert ctx["audit"].verify_chain()


@when(parsers.parse("audit entry {n:d} is edited after the fact"))
def edit_entry(ctx, n):
    ctx["audit"].entries[n - 1]["new"] = "Rejected - not a case"


@then("the audit chain verification fails")
def chain_broken(ctx):
    with pytest.raises(audit_mod.ChainBroken):
        ctx["audit"].verify_chain()


# --- model registry / sensitivity -----------------------------------------------------------
@given(parsers.parse('the locked validation set "{path}"'))
def vset(ctx, path):
    with open(os.path.join(ROOT, path)) as f:
        ctx["vset"] = json.load(f)
    assert ctx["vset"]["locked"] is True


@when("AE-detection sensitivity is measured for the current model")
def measure(ctx):
    recs = ctx["vset"]["records"]
    pos = [r for r in recs if r["label_ae"]]
    neg = [r for r in recs if not r["label_ae"]]
    tp = sum(detection.has_adverse_event(r["text"]) for r in pos)
    tn = sum(not detection.has_adverse_event(r["text"]) for r in neg)
    ctx["sens"], ctx["spec"] = tp / len(pos), tn / len(neg)


@then(parsers.parse("the sensitivity is at least {threshold:f}"))
def sens_ok(ctx, threshold):
    assert ctx["sens"] >= threshold, f"sensitivity {ctx['sens']:.3f} below {threshold}"


@then(parsers.parse('model version "{version}" can be locked in the registry'))
def lockable(ctx, version):
    reg = audit_mod.ModelRegistry()
    reg.register(audit_mod.ModelRecord(version, False, ctx["sens"], ctx["spec"], "validation_set.json"))
    reg.lock(version)
    assert reg.require_locked(version).locked
    ctx["registry"] = reg


@then(parsers.parse('processing with model version "{version}" is refused'))
def refused(ctx, version):
    with pytest.raises(audit_mod.UnvalidatedModel):
        ctx["registry"].require_locked(version)
