import base64
import json
import sys
import tempfile
import unittest
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import deliver_svg as ds
import license_manager as lm


VALID_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 240 180">'
    '<rect id="box-1" x="20" y="20" width="80" height="50" fill="#4E91A5"/>'
    '<text id="lbl-1" x="60" y="50" font-size="12">Sample</text>'
    '</svg>\n'
)

INVALID_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 240 180">'
    '<image id="img-1" x="0" y="0" width="100" height="100" href="data:image/png;base64,AAAA"/>'
    '</svg>\n'
)


def encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


class StandaloneSvgDeliveryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.state = self.root / "state.json"
        self.public = self.root / "public.pem"
        self.key = Ed25519PrivateKey.generate()
        self.public.write_bytes(
            self.key.public_key().public_bytes(
                serialization.Encoding.PEM,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )
        self.draft = self.root / "draft.svg"
        self.draft.write_text(VALID_SVG, encoding="utf-8")

    def activate_buyout(self):
        payload = {
            "product": lm.PRODUCT,
            "version": 3,
            "license_type": "lifetime",
            "machine_code": lm._local_machine_code(),
            "license_id": "deliver-buyout-1",
            "customer": "order-deliver-1",
            "issued_at": 1788192000,
        }
        data = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")
        doc = {"format": "svs-license", "version": 1, "payload": payload, "signature": encode(self.key.sign(data))}
        lic_file = self.root / "buyout.svslicense"
        lic_file.write_text(json.dumps(doc), encoding="utf-8")
        code, res = ds._invoke_license_manager(
            ["import-license", "--file", str(lic_file)],
            state_path=self.state,
            public_key_path=self.public,
        )
        self.assertEqual(code, 0, res)

    def test_reference_reconstruction_allows_one_then_blocks_without_writing_file(self):
        out1 = self.root / "fig1.svg"
        code1, res1 = ds.deliver_svg(
            self.draft, out1, usage_id="ref-fig-1", mode=lm.REFERENCE_RECONSTRUCTION,
            require_text=True, state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code1, 0, res1)
        self.assertEqual(res1["status"], "DELIVERED")
        self.assertTrue(out1.is_file())

        # Revision of the same figure reuses UsageId and does not charge again
        out1_rev = self.root / "fig1_v2.svg"
        code1_rev, res1_rev = ds.deliver_svg(
            self.draft, out1_rev, usage_id="ref-fig-1", mode=lm.REFERENCE_RECONSTRUCTION,
            require_text=True, state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code1_rev, 0, res1_rev)
        self.assertTrue(res1_rev["reused"])
        self.assertTrue(out1_rev.is_file())

        # Second unique figure is blocked before writing file
        out2 = self.root / "fig2.svg"
        code2, res2 = ds.deliver_svg(
            self.draft, out2, usage_id="ref-fig-2", mode=lm.REFERENCE_RECONSTRUCTION,
            require_text=True, state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code2, 4, res2)
        self.assertTrue(res2.get("purchase_required"))
        self.assertIn("不包含 AI 工具/模型第三方使用额度", res2.get("message", ""))
        self.assertIn("XBBen01", res2.get("message", ""))
        self.assertFalse(out2.exists())

    def test_asset_drawing_allows_two_then_blocks_and_buyout_unlocks(self):
        for idx in (1, 2):
            out = self.root / f"asset-{idx}.svg"
            code, res = ds.deliver_svg(
                self.draft, out, usage_id=f"asset-fig-{idx}", mode=lm.SCIENTIFIC_ASSET_DRAWING,
                state_path=self.state, public_key_path=self.public,
            )
            self.assertEqual(code, 0, res)
            self.assertTrue(out.is_file())

        out3 = self.root / "asset-3.svg"
        code3, res3 = ds.deliver_svg(
            self.draft, out3, usage_id="asset-fig-3", mode=lm.SCIENTIFIC_ASSET_DRAWING,
            state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code3, 4, res3)
        self.assertFalse(out3.exists())

        # Activate buyout and retry
        self.activate_buyout()
        code3_paid, res3_paid = ds.deliver_svg(
            self.draft, out3, usage_id="asset-fig-3", mode=lm.SCIENTIFIC_ASSET_DRAWING,
            state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code3_paid, 0, res3_paid)
        self.assertTrue(out3.is_file())

    def test_invalid_svg_and_dry_run_do_not_consume_allowance(self):
        bad = self.root / "bad.svg"
        bad.write_text(INVALID_SVG, encoding="utf-8")
        out_bad = self.root / "bad-out.svg"
        code_bad, _ = ds.deliver_svg(
            bad, out_bad, usage_id="bad-1", mode=lm.REFERENCE_RECONSTRUCTION,
            state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code_bad, 1)
        self.assertFalse(out_bad.exists())

        out_dry = self.root / "dry-out.svg"
        code_dry, res_dry = ds.deliver_svg(
            self.draft, out_dry, usage_id="dry-1", mode=lm.REFERENCE_RECONSTRUCTION,
            dry_run=True, state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code_dry, 0, res_dry)
        self.assertFalse(out_dry.exists())

        # Free trial allowance should still be intact
        out_real = self.root / "real-out.svg"
        code_real, _ = ds.deliver_svg(
            self.draft, out_real, usage_id="real-1", mode=lm.REFERENCE_RECONSTRUCTION,
            state_path=self.state, public_key_path=self.public,
        )
        self.assertEqual(code_real, 0)
        self.assertTrue(out_real.is_file())


if __name__ == "__main__":
    unittest.main()
