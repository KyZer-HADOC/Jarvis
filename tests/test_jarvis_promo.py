import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class JarvisPromoWiringTests(unittest.TestCase):
    def test_voice_prompt_knows_jarvis_promo(self):
        prompt = (ROOT / "core" / "prompt.txt").read_text(encoding="utf-8")
        self.assertIn("Jarvis-6945", prompt)
        self.assertIn("280 Gems", prompt)
        self.assertIn("KryTex-6514", prompt)
        self.assertIn("300 Gems", prompt)
        self.assertIn("When asked for Kry Tex's promo", prompt)
        self.assertIn("never swap or combine the codes", prompt)
        self.assertIn("When asked for Jarvis's promo", prompt)
        self.assertIn("When asked for Kry Tex's promo", prompt)
        self.assertIn("never swap or combine the codes", prompt)
        self.assertIn("https://kyzerhadoc.netlify.app/shop.html", prompt)
        self.assertIn("Do not claim the code has been redeemed", prompt)

    def test_promo_button_is_connected(self):
        ui = (ROOT / "ui.py").read_text(encoding="utf-8")
        self.assertIn('QPushButton("💎 PROMO")', ui)
        self.assertIn("self._promo_btn.clicked.connect(self._show_promo)", ui)
        self.assertIn("def _show_promo(self)", ui)

    def test_promo_dialog_has_both_actions(self):
        ui = (ROOT / "ui.py").read_text(encoding="utf-8")
        self.assertIn('JARVIS_PROMO_CODE = "Jarvis-6945"', ui)
        self.assertIn("JARVIS_PROMO_GEMS = 280", ui)
        self.assertIn("QApplication.clipboard().setText(JARVIS_PROMO_CODE)", ui)
        self.assertIn("QDesktopServices.openUrl(QUrl(GEMS_SHOP_URL))", ui)


if __name__ == "__main__":
    unittest.main()
