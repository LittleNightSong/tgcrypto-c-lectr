"""Build hooks for the ``tgcrypto-c-lectr`` distribution.

The project ships a single top-level extension module (``tgcrypto_lectr``)
rather than a package, so setuptools has no package directory in which to pick
up the accompanying ``tgcrypto_lectr.pyi`` type stub.  ``build_ext`` is extended to
copy the stub into the build tree explicitly, which makes it part of every
wheel (and of ``pip install .``), next to the compiled module.
"""

from pathlib import Path

from setuptools import setup
from setuptools.command.build_ext import build_ext as _build_ext


class build_ext(_build_ext):
    """Copy the top-level type stub together with the compiled extension."""

    def run(self) -> None:
        super().run()
        self.copy_file("tgcrypto_lectr.pyi", Path(self.build_lib) / "tgcrypto_lectr.pyi")


setup(cmdclass={"build_ext": build_ext})
