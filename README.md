![I teach machines to see. Benny Botsch, Machine Learning Engineer for computer vision and MLOps, author of two textbooks.](assets/banner-github.png)

# Hi, I'm Benny

Machine learning engineer in Berlin, focused on computer vision and MLOps. I take models from applied research into software that runs in production, and I care about the parts around the model that make it trustworthy, such as reproducible data, tests, CI and a clean path to deployment.

Since 2020 I have been building AI software end to end, from image processing pipelines in C++ and OpenCV to neural networks in PyTorch, served through FastAPI and shipped in Docker.

More about my work is on my [portfolio website](https://portfolio.bennybotsch.workers.dev/en/).

## 📘 Books

I am the sole author of two German textbooks.

- **Maschinelles Lernen – Grundlagen und Anwendungen** (Machine Learning), Springer Spektrum, 2023. The [Python examples](https://github.com/BenBotsch/Maschinelles-Lernen) are public.
- **Modellbildung und Simulation in den Ingenieurwissenschaften** (Modelling and Simulation in Engineering), De Gruyter, 2024.

## Projects

**[Surface Defect Inspection](https://github.com/BenBotsch/SurfaceDefectInspection)**

Classifies six defect classes on steel surfaces (NEU-DET). A fine-tuned ResNet18 reaches more than 99 % test accuracy (mean of three seeds, 180 images) against just over 60 % for a HOG and linear SVM baseline. It is exported to ONNX, with an INT8 copy at a quarter of the size. A C++ classifier on OpenCV DNN runs the same model, and a parity test compares its preprocessing with Python. Try the [live demo in the browser](https://benbotsch.github.io/SurfaceDefectInspection/).

`PyTorch` `ONNX` `OpenCV` `C++` `CMake` `GitHub Actions`

**[Predictive Maintenance MLOps](https://github.com/BenBotsch/PredictiveMaintenanceMLOps)**

Predicts failures in milling processes (AI4I 2020) with the full lifecycle from training to operation. MLflow tracks runs and registers models, and a new model is promoted only if it validates at least as well as the current one. It is served through FastAPI in a Docker image without MLflow and checks its inputs for drift. Gradient boosting reaches a test PR-AUC of 0.882 and catches 37 of 51 failures with 2 false alarms.

`scikit-learn` `MLflow` `FastAPI` `Docker` `Prometheus` `GitHub Actions`

**[GraphRAGLab](https://github.com/BenBotsch/GraphRAGLab)**

Measures which retrieval method finds the evidence for scientific claims (BEIR SciFact, 300 test claims). Combining BM25 with dense embeddings raises nDCG@10 from 0.642 to 0.672, while a keyphrase graph adds nothing on this dataset. Answers come from a local language model and cite their passages, and a check confirms that every cited passage exists.

`Python` `RAG` `BM25` `Embeddings` `Ollama`

**[FigureKit](https://github.com/BenBotsch/FigureKit)**

Python package for consistent matplotlib figures in light and dark, exported as reproducible SVG, PNG and PDF files with accessibility checks. Available on [PyPI](https://pypi.org/project/figurekit/).

`Python` `matplotlib` `PyPI`

## Templates and examples

- [AgenticEngineeringTemplate](https://github.com/BenBotsch/AgenticEngineeringTemplate) gives Claude Code, Codex and Gemini CLI one shared set of project rules.
- [UniversalProjectTemplate](https://github.com/BenBotsch/UniversalProjectTemplate) sets up new repositories with rules, checks and CI for any language.
- [MLOpsTemplate](https://github.com/BenBotsch/MLOpsTemplate) is a starting point for binary classifiers on tabular data, taken from Predictive Maintenance MLOps.
- [DockerPlayground](https://github.com/BenBotsch/DockerPlayground) builds and tests a C++20 project with CMake, Conan 2 and OpenCV in Docker.
- [ConanPlayground](https://github.com/BenBotsch/ConanPlayground) shows C++ package management with Conan 2, lockfiles and Artifactory.
- [Maschinelles-Lernen](https://github.com/BenBotsch/Maschinelles-Lernen) contains the Python examples from my textbook.

## Tech stack

Python · C++ · PyTorch · TensorFlow · OpenCV · ONNX · scikit-learn · MLflow · FastAPI · Docker · CMake · Conan · GitLab CI · GitHub Actions · SQL · TypeScript · React

## Article

- *Classification of fracture characteristics and fracture mechanisms using deep learning and topography data.* De Gruyter, 2023. Co-author.

## Contact

Find me on [LinkedIn](https://www.linkedin.com/in/benny-botsch-5457251ab/).
