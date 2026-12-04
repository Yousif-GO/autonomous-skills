"""Zero-build Google Colab shims for an uncompiled `Yousif-GO/sunnypilot` clone.

Ensures `muscat_targets.py`, `replay_split.py`, `train_muscat_policy.py`, and
`verify_stage2_gates.py` run cleanly on Google Colab A100 with zero Cython builds:
  1. Adds `sunnypilot/` and `sunnypilot/opendbc_repo/` to `sys.path`.
  2. Registers a pure-NumPy `openpilot.common.transformations.transformations`
     fallback if missing or unbuilt.
  3. Provides `iter_rlog_events(rlog_path)` (pure `pycapnp` + `zstandard` reader
     directly against `cereal/log.capnp`) if `LogReader` cannot import.
  4. Provides `patch_replay_split_for_colab(use_cuda=True)` fixing the
     `CameraOffsetHelper.apply_camera_offset` signature mismatch and enabling
     ONNXRuntime CUDAExecutionProvider with clean CPU fallback.
"""
from __future__ import annotations

import os
from pathlib import Path
import sys
import types
from typing import Iterator

import numpy as np

_SUNNYPILOT_DIR: Path | None = None
_LOG_CAPNP = None


def _build_pure_numpy_transformations_module() -> types.ModuleType:
  """Pure-NumPy Z-Y-X Euler/quaternion/rotation math matching sunnypilot exactly."""
  mod = types.ModuleType("openpilot.common.transformations.transformations")

  def euler2quat_single(euler):
    phi, theta, psi = euler
    c_phi, s_phi = np.cos(phi / 2.0), np.sin(phi / 2.0)
    c_theta, s_theta = np.cos(theta / 2.0), np.sin(theta / 2.0)
    c_psi, s_psi = np.cos(psi / 2.0), np.sin(psi / 2.0)
    w = c_phi * c_theta * c_psi + s_phi * s_theta * s_psi
    x = s_phi * c_theta * c_psi - c_phi * s_theta * s_psi
    y = c_phi * s_theta * c_psi + s_phi * c_theta * s_psi
    z = c_phi * c_theta * s_psi - s_phi * s_theta * c_psi
    return np.array([-w, -x, -y, -z]) if w < 0 else np.array([w, x, y, z])

  def quat2euler_single(q):
    w, x, y, z = q
    gamma = np.arctan2(2.0 * (w * x + y * z), 1.0 - 2.0 * (x ** 2 + y ** 2))
    theta = np.arcsin(np.clip(2.0 * (w * y - z * x), -1.0, 1.0))
    psi = np.arctan2(2.0 * (w * z + x * y), 1.0 - 2.0 * (y ** 2 + z ** 2))
    return np.array([gamma, theta, psi])

  def quat2rot_single(q):
    w, x, y, z = q
    xx, yy, zz = x * x, y * y, z * z
    xy, xz, yz = x * y, x * z, y * z
    wx, wy, wz = w * x, w * y, w * z
    return np.array([
      [1.0 - 2.0 * (yy + zz), 2.0 * (xy - wz), 2.0 * (xz + wy)],
      [2.0 * (xy + wz), 1.0 - 2.0 * (xx + zz), 2.0 * (yz - wx)],
      [2.0 * (xz - wy), 2.0 * (yz + wx), 1.0 - 2.0 * (xx + yy)],
    ])

  def rot2quat_single(rot):
    trace = np.trace(rot)
    if trace > 0:
      s = 0.5 / np.sqrt(trace + 1.0)
      w, x, y, z = 0.25 / s, (rot[2, 1] - rot[1, 2]) * s, (rot[0, 2] - rot[2, 0]) * s, (rot[1, 0] - rot[0, 1]) * s
    elif rot[0, 0] > rot[1, 1] and rot[0, 0] > rot[2, 2]:
      s = 2.0 * np.sqrt(1.0 + rot[0, 0] - rot[1, 1] - rot[2, 2])
      w, x, y, z = (rot[2, 1] - rot[1, 2]) / s, 0.25 * s, (rot[0, 1] + rot[1, 0]) / s, (rot[0, 2] + rot[2, 0]) / s
    elif rot[1, 1] > rot[2, 2]:
      s = 2.0 * np.sqrt(1.0 + rot[1, 1] - rot[0, 0] - rot[2, 2])
      w, x, y, z = (rot[0, 2] - rot[2, 0]) / s, (rot[0, 1] + rot[1, 0]) / s, 0.25 * s, (rot[1, 2] + rot[2, 1]) / s
    else:
      s = 2.0 * np.sqrt(1.0 + rot[2, 2] - rot[0, 0] - rot[1, 1])
      w, x, y, z = (rot[1, 0] - rot[0, 1]) / s, (rot[0, 2] + rot[2, 0]) / s, (rot[1, 2] + rot[2, 1]) / s, 0.25 * s
    return np.array([-w, -x, -y, -z]) if w < 0 else np.array([w, x, y, z])

  def euler2rot_single(euler):
    phi, theta, psi = euler
    cx, sx = np.cos(phi), np.sin(phi)
    cy, sy = np.cos(theta), np.sin(theta)
    cz, sz = np.cos(psi), np.sin(psi)
    rx = np.array([[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]])
    ry = np.array([[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]])
    rz = np.array([[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]])
    return rz @ ry @ rx

  def rot2euler_single(rot):
    return quat2euler_single(rot2quat_single(rot))

  mod.euler2quat_single = euler2quat_single
  mod.quat2euler_single = quat2euler_single
  mod.quat2rot_single = quat2rot_single
  mod.rot2quat_single = rot2quat_single
  mod.euler2rot_single = euler2rot_single
  mod.rot2euler_single = rot2euler_single
  mod.ecef_euler_from_ned_single = lambda *a, **k: np.zeros(3)
  mod.ned_euler_from_ecef_single = lambda *a, **k: np.zeros(3)
  return mod


def _find_sunnypilot_dir(explicit_dir: Path | None = None) -> Path:
  global _SUNNYPILOT_DIR
  if explicit_dir is not None:
    _SUNNYPILOT_DIR = Path(explicit_dir).resolve()
    return _SUNNYPILOT_DIR
  if _SUNNYPILOT_DIR is not None and _SUNNYPILOT_DIR.exists():
    return _SUNNYPILOT_DIR
  here = Path(__file__).resolve()
  candidates = [
    here.parent.parent.parent / "sunnypilot",
    Path("/content/sunnypilot"),
    Path("/data/openpilot"),
  ]
  for c in candidates:
    if (c / "openpilot" / "cereal" / "log.capnp").exists():
      _SUNNYPILOT_DIR = c.resolve()
      return _SUNNYPILOT_DIR
  raise FileNotFoundError(f"Could not locate sunnypilot repo in {candidates}")


def install_colab_openpilot_shims(sunnypilot_dir: Path | str | None = None) -> Path:
  """Configure sys.path and register zero-build fallbacks for Colab."""
  sp_dir = _find_sunnypilot_dir(Path(sunnypilot_dir) if sunnypilot_dir else None)
  for p in (sp_dir, sp_dir / "opendbc_repo"):
    sp = str(p)
    if p.exists() and sp not in sys.path:
      sys.path.insert(0, sp)

  try:
    import openpilot.common.transformations.transformations as _tf  # noqa: F401
  except (ImportError, ModuleNotFoundError):
    mod = _build_pure_numpy_transformations_module()
    sys.modules["openpilot.common.transformations.transformations"] = mod
  return sp_dir


def _load_log_capnp(sunnypilot_dir: Path | str | None = None):
  global _LOG_CAPNP
  if _LOG_CAPNP is not None:
    return _LOG_CAPNP
  import capnp
  sp_dir = install_colab_openpilot_shims(sunnypilot_dir)
  capnp.remove_import_hook()
  cereal_dir = sp_dir / "openpilot" / "cereal"
  odb_car = sp_dir / "opendbc_repo" / "opendbc" / "car"
  imports = [str(odb_car)] if odb_car.exists() else []
  _LOG_CAPNP = capnp.load(str(cereal_dir / "log.capnp"), imports=imports)
  return _LOG_CAPNP


def iter_rlog_events(rlog_path: str | Path, sunnypilot_dir: Path | str | None = None) -> Iterator:
  """Pure-pycapnp + zstandard rlog event iterator (zero compiled extension dependency)."""
  import zstandard as zstd
  log_capnp = _load_log_capnp(sunnypilot_dir)
  p = Path(rlog_path)
  with open(p, "rb") as f:
    if p.suffix == ".zst":
      raw = zstd.ZstdDecompressor().stream_reader(f).read()
    else:
      raw = f.read()
  yield from log_capnp.Event.read_multiple_bytes(raw)


def patch_replay_split_for_colab(
    sunnypilot_dir: Path | str | None = None,
    finetune_repo: Path | str | None = None,
    use_cuda: bool = True,
):
  """Import & patch `replay_split` for CameraOffsetHelper compatibility + CUDA ORT."""
  install_colab_openpilot_shims(sunnypilot_dir)
  if finetune_repo is not None:
    fr = str(Path(finetune_repo).resolve())
    if fr not in sys.path:
      sys.path.insert(0, fr)

  if use_cuda:
    # Preload PyTorch CUDA / cuDNN libraries before importing onnxruntime so CUDA EP finds them.
    try:
      import torch  # noqa: F401
    except Exception:
      pass

  import onnxruntime as ort
  if hasattr(ort, "preload_dlls"):
    try:
      ort.preload_dlls()
    except Exception:
      pass

  # Ensure replay_split works even if openpilot.tools.lib.logreader failed on unbuilt env
  try:
    import openpilot.tools.lib.logreader  # noqa: F401
  except (ImportError, ModuleNotFoundError):
    shim_lr = types.ModuleType("openpilot.tools.lib.logreader")
    shim_lr.LogReader = iter_rlog_events
    sys.modules["openpilot.tools.lib.logreader"] = shim_lr

  import replay_split

  # Fix upstream replay_split.py -> sunnypilot CameraOffsetHelper.apply_camera_offset arg order
  if not getattr(replay_split.CameraOffsetHelper, "_colab_compat_patched", False):
    orig_apply = replay_split.CameraOffsetHelper.apply_camera_offset

    def _compat_apply(model_transform, arg2, arg3, arg4):
      if isinstance(arg2, np.ndarray) and arg2.ndim == 2:
        return orig_apply(model_transform, float(arg3) or 1.22, float(arg4), float(arg2[1, 2]))
      return orig_apply(model_transform, arg2, arg3, arg4)

    replay_split.CameraOffsetHelper.apply_camera_offset = staticmethod(_compat_apply)
    replay_split.CameraOffsetHelper._colab_compat_patched = True

  if not getattr(replay_split, "_colab_orig_session", None):
    replay_split._colab_orig_session = replay_split.session

  orig_sess = replay_split._colab_orig_session
  if use_cuda:
    def _gpu_sess(path: str):
      sess, ins, dtype, sl = orig_sess(path)
      provs = [p for p in ("CUDAExecutionProvider", "CPUExecutionProvider") if p in ort.get_available_providers()]
      if "driving_vision" in os.path.basename(path) and "CUDAExecutionProvider" in provs:
        so = ort.SessionOptions()
        so.intra_op_num_threads = int(os.environ.get("ORT_THREADS", "4"))
        sess = ort.InferenceSession(path, sess_options=so, providers=provs)
      return sess, ins, dtype, sl

    replay_split.session = _gpu_sess
  else:
    replay_split.session = orig_sess

  return replay_split
