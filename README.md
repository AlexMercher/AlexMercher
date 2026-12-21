<div align="center">

<img src="assets/hero.svg" width="100%" alt="Himanshu Ranjan — Mechanistic Interpretability x ML Systems"/>

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/himanshu-ranjan-72320230b)
[![LeetCode](https://img.shields.io/badge/LeetCode-%23FFA116.svg?style=for-the-badge&logo=leetcode&logoColor=white)](https://www.leetcode.com/himanshu_ranjan14)
[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:himanshuranjan2408@gmail.com)
[![Profile Views](https://komarev.com/ghpvc/?username=alexmercher&style=for-the-badge&color=00D2FF&labelColor=0d1117&label=PROFILE%20VIEWS)](https://github.com/AlexMercher)

<br/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=19&duration=3200&pause=700&color=00D2FF&center=true&vCenter=true&width=860&height=44&lines=What+is+this+network+actually+computing%3F;Speech+AI+%26+Deep+Learning+%40+Samsung+PRISM;Top+10+%40+Kodikon+Hackathon+(350%2B+teams);Circuits+%E2%80%A2+Features+%E2%80%A2+Superposition+%E2%80%A2+Evals" alt="Typing SVG" />
</a>

</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## `$ whoami`

```python
class Himanshu:
    role      = "AI researcher & builder"
    obsession = "Mechanistic Interpretability: reverse-engineering what neural nets learn"
    day_job   = "Speech AI @ Samsung PRISM (wav2vec2, LOSO-rigorous evaluation)"
    education = "B.E. AI & Data Science, MSRIT Bangalore (2023-2027), 9.4 CGPA"
    believes  = ["accuracy numbers are worthless without leakage-free evals",
                 "if you can't explain the circuit, you don't understand the model",
                 "ship it, then open it up and look inside"]
```

<img src="assets/divider.svg" width="100%" alt=""/>

## 🔬 Mechanistic Interpretability

I'm fascinated by the idea that a trained network is not a black box. It's a program, and programs can be read. My interest sits at the intersection of **rigorous ML systems** and **understanding what they learn**.

<div align="center">
<img src="assets/interp.svg" width="100%" alt="Attention patterns, residual stream and superposition illustrations"/>
</div>

<br/>

| Thread I'm pulling on | Why it grabs me |
|:---|:---|
| **Circuits & induction heads** | Small, human-readable algorithms hiding inside attention heads. In-context learning, decompiled. |
| **Superposition & sparse autoencoders** | Models pack far more features than they have neurons. SAEs try to unpack them into monosemantic directions. |
| **Residual stream & logit lens** | Treat the stream as a shared bus and watch the prediction form layer by layer. |
| **Activation patching & causal tracing** | Move from "correlated with" to "causally responsible for". |
| **Probing speech models** | Where do *arousal* and *valence* live across wav2vec2's layers? Is that representation linear? Which heads carry prosody? |

**Why it fits my work.** At Samsung PRISM I use wav2vec2 embeddings and eGeMAPS features for speech emotion recognition. Next to the leakage-free LOSO evals, the open question is *why* the model's representations work, and where they break. That is an interpretability question.

**Reading list / toolbox:** *A Mathematical Framework for Transformer Circuits* · *In-context Learning and Induction Heads* · *Toy Models of Superposition* · *Towards Monosemanticity* · TransformerLens · ARENA curriculum

<img src="assets/divider.svg" width="100%" alt=""/>

## 🎙️ Research: Samsung PRISM (Jan - Jun 2026)

Speaker-independent **speech emotion recognition** and emotion-aware wake-word detection with PyTorch, Transformers and wav2vec2.

<div align="center">
<img src="assets/metrics.svg" width="100%" alt="Samsung PRISM results chart"/>
</div>

<br/>

- **Hierarchical arousal→valence classifier** (attention pooling, focal loss, acoustic fusion): four-class accuracy **55.35% → 78.74%**.
- **LOSO evaluation** exposed a **28.4 pp** gap between a leaky random split (82.0%) and the real number (53.6%). That is why I distrust unqualified benchmark numbers.
- **Fusion:** 88-d eGeMAPS + 768-d wav2vec2 (+4.41 pp), utterance-level HMM smoothing (+2.41 pp).
- **Wake word:** 96% recall at 4% FPR, 29 ms latency.
- Trained GPU-only with CUDA and Torch AMP.

<img src="assets/divider.svg" width="100%" alt=""/>

## 🚀 Featured Projects

<table>
<tr>
<td width="50%" valign="top">

### 🚨 [RapidAid](https://github.com/AlexMercher/Rapid-Aid-Mini)
**Multimodal accident-detection pipeline**

Six-signal video reasoning (detection, tracking, velocity, optical flow, disappearance, geometry) fused with Florence-2 and Groq LLM validation to cut false positives.

`Python` `YOLO11` `Florence-2` `Groq` `Ollama` `Streamlit`

</td>
<td width="50%" valign="top">

### 🛡️ [EdgeSync](https://github.com/BlueBolt0/EdgeSync)
**Adversarial privacy defense, on-device**

DCT frequency-domain noise that poisons Stable Diffusion fine-tuning on personal photos, at **SSIM 0.80-0.88**. TFLite models predict perturbation parameters on the phone.

`TensorFlow` `TFLite` `Dart` `DCT`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 💰 [Money-Tracker](https://github.com/AlexMercher/Money-Tracker)
**Offline-first biometric finance app**

Hive-backed Flutter app with biometric and PIN lock, PDF reports, and a custom **Trie** for instant category auto-suggest.

`Flutter` `Dart` `Hive`

</td>
<td width="50%" valign="top">

### 💻 [CPU-Scheduling-Algorithms](https://github.com/AlexMercher/CPU-scheduling-algorithms)
**Multi-core OS scheduler simulator**

FCFS, SJF, SRTF, Priority, RR, MLQ and MLFQ with interactive Gantt charts and per-core utilization analytics.

`Python` `Node.js` `TypeScript`

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt=""/>

## 🛠️ Toolbox

<div align="center">

[![Stack](https://skillicons.dev/icons?i=py,pytorch,tensorflow,opencv,scikitlearn,cpp,c,ts,js,dart,flutter,nodejs,react,fastapi,flask,docker,linux,git,mysql,mongodb,sqlite,postgres&theme=dark&perline=11)](https://skillicons.dev)

`wav2vec2` · `eGeMAPS` · `LOSO CV` · `Florence-2` · `Groq` · `CrewAI` · `DCT perturbations` · `TFLite` · `Torch AMP` · `Hive`

</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## 🏅 Highlights

| | Milestone | Detail |
|:---:|:---|:---|
| 🥇 | **Kodikon Hackathon 2025** | Top 10 finalist among 350+ teams (PES University) |
| 🎯 | **Samsung PRISM Hackathon** | Selected for the final round among 100+ teams |
| 🔬 | **Samsung PRISM Research Intern** | Speech emotion recognition & wav2vec2 |
| 🎓 | **9.4 / 10 CGPA** | B.E. AI & Data Science, MS Ramaiah Institute of Technology |

<img src="assets/divider.svg" width="100%" alt=""/>

## 📊 Activity

<div align="center">

<a href="https://www.leetcode.com/himanshu_ranjan14">
  <img src="https://leetcard.jacoblin.cool/himanshu_ranjan14?theme=dark&font=JetBrains%20Mono&ext=contest" alt="LeetCode stats" />
</a>

<br/>

<img height="180" src="https://github-readme-stats-fast.vercel.app/api?username=AlexMercher&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117&title_color=00D2FF&icon_color=00D2FF&text_color=ffffff&count_private=true" alt="GitHub Stats" />
<img height="180" src="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=AlexMercher&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d1117&title_color=00D2FF&text_color=ffffff&langs_count=8" alt="Top Languages" />

<img width="70%" src="https://streak-stats.demolab.com?user=AlexMercher&theme=tokyonight&hide_border=true&background=0d1117&ring=00D2FF&fire=00D2FF&currStreakLabel=00D2FF&sideLabels=ffffff&dates=888888" alt="GitHub Streak" />

</div>

## 🐍 Contribution Snake

<div align="center">

<img alt="Contribution Snake" src="https://raw.githubusercontent.com/AlexMercher/AlexMercher/output/snake.svg" />

</div>

<div align="center">

<sub>Interested in interpretability, speech AI or ML systems? <a href="https://www.linkedin.com/in/himanshu-ranjan-72320230b">Let's talk</a> · <a href="mailto:himanshuranjan2408@gmail.com">Email</a></sub>

</div>
