# SPDX-License-Identifier: Apache-2.0
"""Environment smoke test: the CI image has everything the prototype needs."""


def test_core_dependencies_import():
    import pandas
    import sklearn
    import streamlit

    assert pandas.__version__ and sklearn.__version__ and streamlit.__version__
