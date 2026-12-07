import pytest
import mobile.btpair as mod

CASES = [
    ("btp_address_dedup", (1,)),
    ("btp_connect_callback", (1,)),
    ("btp_system_result", (1,)),
    ("btp_rescan_toggle", (1,)),
    ("btp_target_identity", (1,)),
    ("btp_rssi_sort", (1,)),
    ("load_btpair", (1,)),
    ("build_btpair", (1,)),
    ("render_btpair", (1,)),
    ("validate_btpair", (1,)),
    ("metrics_btpair", (1,)),
    ("audit_btpair", (1,)),
    ("fallback_btpair", (1,)),
    ("determinism_btpair", (1,)),
    ("replay_btpair", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
