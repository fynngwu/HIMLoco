## Learning-based Locomotion Control from OpenRobotLab
This repository contains learning-based locomotion control research from OpenRobotLab, currently including [Hybrid Internal Model](/projects/himloco/README.md) & [H-Infinity Locomotion Control](/projects/h_infinity/README.md).
## 🔥 News
- [2024-04] Code of HIMLoco is released.
- [2024-04] We release the [paper](https://arxiv.org/abs/2404.14405) of H-Infinity Locomotion Control. Please check the :point_right: [webpage](https://junfeng-long.github.io/HINF/) :point_left: and view our demos! :sparkler:
- [2024-01] HIMLoco is accepted by ICLR 2024.
- [2023-12] We release the [paper](https://arxiv.org/abs/2312.11460) of HIMLoco. Please check the :point_right: [webpage](https://junfeng-long.github.io/HIMLoco/) :point_left: and view our demos! :sparkler:

## 📝 TODO List
- \[x\] Release the training code of HIMLoco, please see `rsl_rl/rsl_rl/algorithms/him_ppo.py`.
- \[ \] Release deployment guidance of HIMLoco.
- \[ \] Release the training code of H-Infinity Locomotion Control.
- \[ \] Release deployment guidance of H-Infinity Locomotion Control.

## 📚 Getting Started

### Installation

We test our codes under the following environment:

- Ubuntu 20.04
- NVIDIA Driver: 525.147.05
- CUDA 12.0
- Python 3.7.16
- PyTorch 1.10.0+cu113
- Isaac Gym: Preview 4

1. Create an environment and install PyTorch:

  - `conda create -n himloco python=3.7.16`
  - `conda activate himloco`
  - `pip3 install torch==1.10.0+cu113 torchvision==0.11.1+cu113 torchaudio==0.10.0+cu113 -f https://download.pytorch.org/whl/cu113/torch_stable.html`

2. Install Isaac Gym:
  - Download and install Isaac Gym Preview 4 from https://developer.nvidia.com/isaac-gym
  - `cd isaacgym/python && pip install -e .`

3. Clone this repository.

  - `git clone https://github.com/OpenRobotLab/HIMLoco.git`
  - `cd HIMLoco`


4. Install HIMLoco.
  - `cd rsl_rl && pip install -e .`
  - `cd ../legged_gym && pip install -e .`

**Note:** Please use legged_gym and rsl_rl provided in this repo, we have modefications on these repos.

### Installation with uv (Recommended for modern GPUs)

If your GPU architecture is newer than Ampere (e.g., RTX 30/40 series, compute capability >= 8.0), the original `cu113` build will not work due to JIT compilation errors (`nvrtc: error: invalid value for --gpu-architecture`). Use this method instead.

Tested environment:
- Ubuntu 22.04 / 24.04
- NVIDIA Driver 590.x (CUDA 13.1)
- Python 3.8.20
- PyTorch 2.0.1+cu118
- Isaac Gym: Preview 4

1. Create venv and install PyTorch:

```bash
cd HIMLoco
uv venv .venv --python 3.8
source .venv/bin/activate
uv pip install torch==2.0.1+cu118 torchvision==0.15.2+cu118 torchaudio==2.0.2+cu118 -f https://download.pytorch.org/whl/cu118/torch_stable.html
```

2. Install dependencies:

```bash
uv pip install setuptools==59.5.0
cd <isaacgym_path>/python && uv pip install -e .
cd <HIMLoco_path>/rsl_rl && uv pip install -e .
cd <HIMLoco_path>/legged_gym && uv pip install -e .
uv pip install tensorboard "numpy<1.24"
```

3. Verify:

```bash
cd <HIMLoco_path>/legged_gym/legged_gym/scripts && python train.py
```

#### Pitfalls encountered

1. **`uv venv` 创建的环境没有 `pip`**: `uv venv` 生成的虚拟环境不包含 `pip` 可执行文件，必须使用 `uv pip` 来安装包。如果直接运行 `pip install ...` 会报 `pip: command not found`。所有安装命令都需要用 `uv pip` 替代 `pip`。

2. **`np.float` AttributeError**: numpy >= 1.24 removed deprecated `np.float` alias used by Isaac Gym. Fix: `uv pip install "numpy<1.24"`.

3. **`distutils.version.LooseVersion` AttributeError**: PyTorch 1.x's `torch.utils.tensorboard` uses `from setuptools import distutils; distutils.version.LooseVersion`, but setuptools >= 60 removed `version` from its vendored `distutils`. Fix: `uv pip install setuptools==59.5.0`.

4. **`pkg_resources` ModuleNotFoundError**: Python 3.8 via uv does not bundle `setuptools` by default. PyTorch 1.x needs `pkg_resources` at import time. Fix: `uv pip install setuptools` (handled by pinning to 59.5.0 above).

5. **`nvrtc: error: invalid value for --gpu-architecture`**: PyTorch 1.10.0+cu113's NVRTC does not recognize GPU architectures newer than Ampere (sm_80). This causes JIT-compiled CUDA kernels (e.g., Isaac Gym's `torch_rand_float`) to fail at runtime. Fix: use PyTorch 2.0.1+cu118 or newer, which supports Ada (sm_89) and later architectures.

### Tutorial

1. Train a policy:

  - `cd legged_gym/legged_gym/scripts`
  - `python train.py`

2. Play and export the latest policy:
  - `cd legged_gym/legged_gym/scripts`
  - `python play.py`


## 🔗 Citation

If you find our work helpful, please cite:

```bibtex
@inproceedings{long2023him,
  title={Hybrid Internal Model: Learning Agile Legged Locomotion with Simulated Robot Response},
  author={Long, Junfeng and Wang, ZiRui and Li, Quanyi and Cao, Liu and Gao, Jiawei and Pang, Jiangmiao},
  booktitle={The Twelfth International Conference on Learning Representations},
  year={2024}
}

@misc{long2024hinf,
  title={Learning H-Infinity Locomotion Control}, 
  author={Junfeng Long and Wenye Yu and Quanyi Li and Zirui Wang and Dahua Lin and Jiangmiao Pang},
  year={2024},
  eprint={2404.14405},
  archivePrefix={arXiv},
}
```

## 📄 License
<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-nc-sa/4.0/80x15.png" /></a>
<br />
This work is under the <a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License</a>.

## 👏 Acknowledgements
- [legged_gym](https://github.com/leggedrobotics/legged_gym): Our codebase is built upon legged_gym.
