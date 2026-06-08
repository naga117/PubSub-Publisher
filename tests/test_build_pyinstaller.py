import unittest
from unittest.mock import patch

import build_pyinstaller


class TestBuildPyInstaller(unittest.TestCase):
    def test_normalize_architecture_aliases(self) -> None:
        self.assertEqual(build_pyinstaller._normalize_architecture("arm64"), "arm64")
        self.assertEqual(build_pyinstaller._normalize_architecture("aarch64"), "arm64")
        self.assertEqual(build_pyinstaller._normalize_architecture("AMD64"), "x86_64")
        self.assertEqual(build_pyinstaller._normalize_architecture("x64"), "x86_64")

    def test_rejects_unsupported_architecture(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unsupported architecture"):
            build_pyinstaller._normalize_architecture("i386")

    @patch("build_pyinstaller._pyinstaller_executable")
    @patch("build_pyinstaller._ensure_macos_icon")
    @patch("build_pyinstaller.subprocess.call")
    @patch("build_pyinstaller._python_architecture", return_value="arm64")
    def test_passes_target_architecture_to_spec(
        self,
        _mock_python_architecture,
        mock_subprocess_call,
        _mock_ensure_macos_icon,
        mock_pyinstaller_executable,
    ) -> None:
        mock_pyinstaller_executable.return_value = "/tmp/pyinstaller"
        mock_subprocess_call.return_value = 0

        result = build_pyinstaller.main(["--target-arch", "arm64"])

        self.assertEqual(result, 0)
        env = mock_subprocess_call.call_args.kwargs["env"]
        self.assertEqual(env["PUBSUB_TARGET_ARCH"], "arm64")

    @patch("build_pyinstaller._python_architecture", return_value="x86_64")
    def test_rejects_cross_architecture_environment(self, _mock_python_architecture) -> None:
        with self.assertRaisesRegex(RuntimeError, "native arm64 Python"):
            build_pyinstaller.main(["--target-arch", "arm64"])


if __name__ == "__main__":
    unittest.main()
