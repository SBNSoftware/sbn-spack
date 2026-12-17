# Copyright 2013-2021 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

# ----------------------------------------------------------------------------
# If you submit this package back to Spack as a pull request,
# please first remove this boilerplate and all FIXME comments.
#
# This is a template package file for Spack.  We've put "FIXME"
# next to all the things you'll want to change. Once you've handled
# them, you can save this file and test your package like this:
#
#     spack install sbanaobj
#
# You can edit this file again by typing:
#
#     spack edit sbanaobj
#
# See the Spack documentation for more information on packaging.
# ----------------------------------------------------------------------------

import os
import sys

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *


class Sbnanaobj(CMakePackage):
    """FIXME: Put a proper description of your package here."""


    homepage = "https://github.com/SBNSoftware/sbnanaobj"
    url = "https://github.com/SBNSoftware/sbnanaobj/archive/refs/tags/v09_17_04.tar.gz"
    git_base="https://github.com/SBNSoftware/sbnanaobj.git"
    git = git_base
    list_url = "https://github.com/SBNSoftware/sbnanaobj/tags"


    version("develop", branch="develop", get_full_repo=True)
    version("10.14.02.10", sha256="57c2567ab7ef0423082d3d118785409744dde899bab4651b4e80161831ee5415")
    version("11.01.00", sha256="e913eeaccda1bcd3d94377b357d40d467c6a6d48560bb4973df38858d1835426")
    version("11.00.00", sha256="c30d0e2c4f446a5d4c9b165001f642e7b951b1f09de5dbcb349ac8d1d3e29859")
    version("10.32.00", sha256="bea371635e5afd2cc4ed8baddd72719aa652a1e2e7f33184e5d054309d934197")
    version("10.27.00", sha256="65e7606ab90770f219341f38f7b0111246591aed1e639783c800b26696b0fc8f")
    version("10.26.00", sha256="974a6471dc013dc005ef4133c4acfcfc3e59bf45b6d1904e2aa9111ac97d028c")
    version("10.23.00", sha256="c0079c142fb0111e6f6ad96a92a4caedccd10399c09e3838b8ad4dc4f5589fe6")
    version("10.21.01", sha256="b6b3c7dcd47263a965a3b8aab117009d6249bb0af84bfdd453155fb2fc6abab5")
    version("10.20.09", sha256="ef85a8a61d091d8ad07b8241d7804d547a737e1671a8d4b97a73681a0ca05a3c")
    version("10.20.03", sha256="9f8610e9d749c0b908269fd29ba737333007605f2f8eda9417a81e78ad55cbcc")
    version("10.00.13", sha256="3a0e004fa0176da7c907b3708013a0302079c7bab540c1a602278ebb2584183d")
    version("10.00.12", sha256="224c1ede5550f8ad5837a7cf99e4961adf8ee71d98d45234f1ce0cda80ae2dbd")
    version("10.00.04", sha256="7f53cfedfba6e864e438a949ad6c314faf627435f98984786b7713d010579eea")
    version("10.00.00", sha256="268492c6394a8090e1ac93bc5a47abcaac8b808d972d1bb57de25d3887802b28")
    version("09.23.02.01", sha256="88bf520e81e96311e62487efa4b01baed07e17ed4ab097ed31eaea792db0fea9")
    version("09.23.02", sha256="be2ea1ab0f6e99e30608b41b851694d7e14e1d30abbd66f18d11956c78700bbf")
    version(
        "09.17.06.06", sha256="e943ca9411282fdd1d3d8b635b706d777722857426488188b39d2bb6c9cd3947"
    )
    version("09.17.06.02", checksum="9a052bf48c90d48009c9cbdc789831b8")
    version(
        "09.17.06.01", sha256="4b74e17e5051af8f9c3f324199e69fbe1872a50a6f188bee205f334cac646ced"
    )
    version("09.17.04", sha256="06f4534f5b5022162fae07581a53d16ca3a7b3bd27e42738c8ce33558ca0b348")
    version("09.17.02", sha256="985796b3b49a2d3fc93984b65169593c1483e29df78c98ac6c215eae88b59b7e")

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    patch("justin_ml.patch", when="+ml")
    patch("Nate_ml.patch", when="+ml")
    patch("v09_23_02.patch", when="@09.23.02")
    patch("v09_17_06_06.patch", when="@09.17.06.06")
    patch("v09_17_06_02.patch", when="@09.17.06.02")
    patch("v09_17_06_01.patch", when="@09.17.06.01")
    patch("v09_17_04.patch", when="@09.17.04")
    patch("v09_17_02.patch", when="@09.17.02")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("root")
    depends_on("py-srproxy")
    depends_on("castxml")
    depends_on("py-pygccxml")
    depends_on("cetmodules", type="build")

    def patch(self):
        filter_file('/sbnanaobj/sbnanaobj/StandardRecord/','/sbnanaobj/StandardRecord/',
                    'sbnanaobj/StandardRecord/Flat/CMakeLists.txt')
        filter_file('/sbnanaobj/sbnanaobj/StandardRecord/','/sbnanaobj/StandardRecord/',
                     'sbnanaobj/StandardRecord/Proxy/CMakeLists.txt')

    def url_for_version(self, version):
        url = "https://github.com/SBNSoftware/{0}/archive/v{1}.tar.gz"
        return url.format(self.name, version.underscored)

    def cmake_args(self):
        args = ["-DCMAKE_CXX_STANDARD={0}".format(self.spec.variants["cxxstd"].value)]
        return args

    def setup_build_environment(self, spack_env):
        spack_env.set("SBNANAOBJ_DIR", "%s" % self.stage.source_path)
        spack_env.set("MRB_BUILDDIR", "%s" % self.build_directory)
        spack_env.set("ROOT_INC", "%s" % self.spec["root"].prefix.include)
