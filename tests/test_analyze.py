import math
import os
import struct
import tempfile
import unittest
import wave

from subforma_dsp.analyze import analyze_wav


class AnalyzeWavTests(unittest.TestCase):
    def make_wav(self, samples):
        handle = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        handle.close()
        with wave.open(handle.name, "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(8000)
            wav.writeframes(struct.pack("<" + "h" * len(samples), *samples))
        self.addCleanup(lambda: os.unlink(handle.name))
        return handle.name

    def test_silence(self):
        result = analyze_wav(self.make_wav([0] * 100))
        self.assertIsNone(result["sample_peak_dbfs"])
        self.assertIsNone(result["rms_dbfs"])
        self.assertIsNone(result["crest_factor_db"])

    def test_constant_signal(self):
        result = analyze_wav(self.make_wav([16384] * 80))
        self.assertAlmostEqual(result["sample_peak_dbfs"], -6.0205999, places=4)
        self.assertAlmostEqual(result["rms_dbfs"], -6.0205999, places=4)
        self.assertAlmostEqual(result["crest_factor_db"], 0, places=6)
        self.assertAlmostEqual(result["duration_seconds"], 0.01)

    def test_crest_factor(self):
        result = analyze_wav(self.make_wav([0, 16384, 0, -16384]))
        self.assertAlmostEqual(result["crest_factor_db"], 20 * math.log10(math.sqrt(2)), places=5)


if __name__ == "__main__":
    unittest.main()
