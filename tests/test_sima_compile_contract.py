import numpy as np
import pytest

from model_studio.sima_compile import (
    compile_onnx_model,
    output_shapes,
    prepare_calibration_images,
)


def test_sima_calibration_converts_nchw_to_afe_nhwc():
    nchw = np.arange(2 * 3 * 8 * 8, dtype=np.float32).reshape(2, 3, 8, 8)

    result = prepare_calibration_images(nchw, (1, 3, 8, 8), sample_limit=1)

    assert result.shape == (1, 8, 8, 3)
    assert result.flags.c_contiguous
    np.testing.assert_array_equal(result[0], nchw[0].transpose(1, 2, 0))


def test_sima_calibration_accepts_nhwc_and_single_image():
    nhwc = np.ones((8, 8, 3), dtype=np.float64)

    result = prepare_calibration_images(nhwc, (1, 3, 8, 8), sample_limit=10)

    assert result.shape == (1, 8, 8, 3)
    assert result.dtype == np.float32
    assert result.flags.c_contiguous


@pytest.mark.parametrize(
    "outputs, expected",
    [
        ({"logits": np.zeros((1, 3))}, {"logits": [1, 3]}),
        ([np.zeros((1, 3)), np.zeros((1, 2, 8, 8))], {"0": [1, 3], "1": [1, 2, 8, 8]}),
        (np.zeros((1, 3)), {"0": [1, 3]}),
    ],
)
def test_sima_software_output_shapes_support_sdk_container_types(outputs, expected):
    assert output_shapes(outputs) == expected


@pytest.mark.parametrize(
    "shape, sample_limit",
    [((2, 3, 8), 1), ((1, 3, 9, 8), 1), ((1, 3, 8, 8), 0)],
)
def test_sima_calibration_rejects_invalid_shapes_or_sample_limits(shape, sample_limit):
    with pytest.raises(ValueError):
        prepare_calibration_images(np.zeros(shape), (1, 3, 8, 8), sample_limit)


def test_sima_compile_rejects_non_modalix_before_loading_vendor_sdk(tmp_path):
    with pytest.raises(ValueError, match="Modalix"):
        compile_onnx_model(
            tmp_path / "model.onnx",
            tmp_path / "calibration.npz",
            tmp_path / "out",
            "input",
            (1, 3, 8, 8),
            target_name="other",
        )
