# Weight-Space Programming: Papers, Code, Models and Guides

An annotated collection of research on representing and constructing programs in neural-network weights: formal compilation, trained weight generators, LLM reasoning over weights, and experimental feedback.

[Read the guide](https://weightspaceprogramming.tech/) · [Search the collection](https://weightspaceprogramming.tech/research/) · [BibTeX](citations.bib) · [JSON](library.json) · [Dated releases](https://github.com/weightspaceprogramming/reading-list/releases)

210 resources. Updated 2026-12-28.

## Start here

- [How neural networks represent programs](https://weightspaceprogramming.tech/learn/how-neural-networks-represent-programs/) — concepts and concrete examples.
- [Compare construction methods](https://weightspaceprogramming.tech/learn/comparing-methods/) — construction inputs, training, saved artifacts and execution.
- [Choose a reading path](https://weightspaceprogramming.tech/learn/reading-paths/).
- [Research history](https://weightspaceprogramming.tech/history/) — contributions, dates and original sources.
- [Build a reusable neural function](https://weightspaceprogramming.tech/build/reusable-neural-function/) — a Program-as-Weights example with a [playground](https://programasweights.com/playground).
- [Code and implementations](https://weightspaceprogramming.tech/build/code-and-implementations/) — Python examples, original experiment repositories, models and setup instructions.
- [Run the examples](https://github.com/weightspaceprogramming/examples) — PAW urgency and routing, Tracr compilation, and [Sparks weight heatmaps](https://github.com/weightspaceprogramming/examples/blob/main/WEIGHT_READING.md).

## Contents

- [Foundations and formal compilation](#foundations-and-formal-compilation)
- [Trained compilers and weight generators](#trained-compilers-and-weight-generators)
- [Numerical weight editing and task adaptation](#numerical-weight-editing-and-task-adaptation)
- [LLM reasoning over weights and experimental feedback](#llm-reasoning-over-weights-and-experimental-feedback)
- [Replications, criticism and responses](#replications-criticism-and-responses)
- [Tutorials, tools and collections](#tutorials-tools-and-collections)

Dates below are the first public dates recorded for each resource; conference years are shown separately.

## Foundations and formal compilation

### [Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks](https://people.idsia.ch/~juergen/fastweights/)

Jürgen Schmidhuber.

Neural Computation · 1992

An early weight-generating system: one network learns to change another network’s weights, using those changes as temporary memory.

[Paper and abstract](https://people.idsia.ch/~juergen/fastweights/) · [Research profile](https://weightspaceprogramming.tech/research/fast-weight-memories/)

### [A Neural Compiler](https://blob.lisn.upsaclay.fr/publication/tcs.pdf)

Frédéric Gruau, Jean-Yves Ratajszczak, Gilles Wiber.

Theoretical Computer Science · 1995

Translates Pascal programs into neural networks that implement their computations.

[Full paper](https://blob.lisn.upsaclay.fr/publication/tcs.pdf) · [Research profile](https://weightspaceprogramming.tech/research/a-neural-compiler/)

### [Thinking Like Transformers](https://proceedings.mlr.press/v139/weiss21a.html)

Gail Weiss, Yoav Goldberg, Eran Yahav.

ICML 2021 · 2021-06-13

Introduces RASP, a language for expressing sequence computations in terms of transformer operations.

[Published paper](https://proceedings.mlr.press/v139/weiss21a.html) · [Original preprint](https://arxiv.org/abs/2106.06981) · [Research profile](https://weightspaceprogramming.tech/research/thinking-like-transformers/)

### [Tracr: Compiled Transformers as a Laboratory for Interpretability](https://arxiv.org/abs/2301.05062)

David Lindner, János Kramár, Sebastian Farquhar, Matthew Rahtz, Thomas McGrath, Vladimir Mikulik.

NeurIPS 2023 · 2023-01-12

Compiles RASP programs into transformer weights with known computational structure.

[Paper](https://arxiv.org/abs/2301.05062) · [Full text](https://arxiv.org/html/2301.05062) · [Code](https://github.com/google-deepmind/tracr) · [Research profile](https://weightspaceprogramming.tech/research/tracr/)

### [Spec2Weights: Certifying Networks that a Language Model Writes from a Specification](https://arxiv.org/abs/2611.34711)

Soumik Bhattacharjee, Musa Tur Farazi, Md Nasir Uddin, Tishna Sabrina, Chowdhury Mohammad Rakin Haider.

arXiv · 2026-11-25

A language model writes the weights of a small network from a specification. A certificate proves which inputs it handles exactly in float32. PAW compiles natural-language descriptions of fuzzy functions. In Spec2Weights, the language model writes Python that sets a network’s weights from an exact specification.

[Paper](https://arxiv.org/abs/2611.34711) · [Full text](https://arxiv.org/html/2611.34711v1) · [PAW citation](https://arxiv.org/html/2611.34711v1#S2.SS0.SSS0.Px1.p1) · [Research profile](https://weightspaceprogramming.tech/research/spec2weights/)

### [The Singularity is 4 Bits: Compiling Bounded Specialist Chains for Local Neuromorphic Execution](https://zenodo.org/records/24142767)

Jacob Westerbeck.

Zenodo · 2026-11-11

Westerbeck fits a classifier to examples from a written rule and packs its weights into four-bit synapses. Program-as-Weights uses a trained neural compiler to turn a natural-language function description into a LoRA adapter for a frozen interpreter. Both build the function once for repeated local use. The specialists pass typed state from one decision to the next. In the Akida simulator, they completed all 15 test trajectories across three tasks.

[Paper](https://zenodo.org/records/24142767) · [Full text](https://zenodo.org/api/records/24142767/files/singularity-4bits-v4.pdf/content) · [Research profile](https://weightspaceprogramming.tech/research/compiling-bounded-specialist-chains/)

### [Handwired](https://github.com/chenglou/handwired)

Cheng Lou.

GitHub

Compiles JavaScript builder programs into numeric networks of weighted sums, products and ReLU operations. The demos run stateful browser interfaces, train compiled weights and search JSON documents with WebGPU.

[Code](https://github.com/chenglou/handwired) · [Tutorial](https://github.com/chenglou/handwired/blob/main/docs/tutorial.md) · [Research profile](https://weightspaceprogramming.tech/research/handwired/)

### [A CPU Inside an LLM: Zero-Gradient Compilation of Exact Circuits into Pretrained Weights](https://arxiv.org/abs/2611.26450)

Tanmay Sah.

arXiv · 2026-11-19

Compiles arithmetic and Boolean circuits into added coordinates of a pretrained language model. An analytical compiler schedules gates, allocates circuit wires and emits sparse weight patches matched to the tokenizer and model layers. Circuit weights are constructed without gradient training; unlabeled forward passes calibrate normalization. Granite and Qwen execute the circuits through widened layers or a factorized sparse runtime, then resume language generation.

[Paper](https://arxiv.org/abs/2611.26450) · [Full text](https://arxiv.org/html/2611.26450v1) · [Research profile](https://weightspaceprogramming.tech/research/cpu-inside-llm/)

### [LoopedLeaf v11.0](https://huggingface.co/jstarks/LeafWSP)

jstarks.

Hugging Face · 2026-12-26

LoopedLeaf v11.0 runs 195 operations on four shared transformer layers. The operations reuse nine families of circuits. A compiler derives the weights directly from the algorithms. To sort [3, 1, 2], the network returns indices [1, 2, 0]. Python reads the original values in that order.

[Code and model](https://huggingface.co/jstarks/LeafWSP) · [Research profile](https://weightspaceprogramming.tech/research/leafwsp/)

### [qwenLab: Qwen runs its own ML lab](https://github.com/DeepakSingh98/qwenlab)

Deepak Singh.

GitHub

A weight-programmed training engine appended to Qwen3.5-9B runs experiments on six small transformers. Fixed neural layers implement forward and backward passes, AdamW updates, data sampling, cloning and evaluation. The engine updates learner parameters stored in recurrent memory while its constructed weights and Qwen’s pretrained weights stay fixed. Qwen selects learning rates and weight decay from returned measurements. The released modular-addition session reports 49.09% test accuracy against 15.68% for its unchanged-hyperparameter control.

[Code](https://github.com/DeepakSingh98/qwenlab) · [Project](https://deepaksingh98.github.io/projects/qwenlab/) · [Research profile](https://weightspaceprogramming.tech/research/qwenlab/)

### [Certified Mechanistic Edits: Behavioral Guarantees for Skill Removal and Preservation](https://arxiv.org/html/2610.03502v2)

Md Sazid Uddin, Md. Khairul Alam Mazumder, M. F. Mridha.

arXiv preprint · 2026-10-02

Certified Mechanistic Edits proves that an intervention removes one specified behavior and preserves another throughout a continuous input region. The verifier takes a network, an explicit intervention, and mathematical specifications of the target and retained behaviors. SMT solving certifies piecewise-linear models; bound propagation handles softmax and LayerNorm transformers. The experiments verify ReLU networks and small transformers, producing certificates, counterexamples, and certified perturbation radii.

[Paper](https://arxiv.org/html/2610.03502v2) · [Code](https://github.com/manchitro/certified-mech-edits) · [Research profile](https://weightspaceprogramming.tech/research/certified-mechanistic-edits/)

### [A Modern Self-Referential Weight Matrix That Learns to Modify Itself](https://proceedings.mlr.press/v162/irie22b.html)

Kazuki Irie, Imanol Schlag, Róbert Csordás, Jürgen Schmidhuber.

ICML 2022 · 2021-12

A self-referential weight matrix learns to rewrite itself after each input. The matrix produces a key, a query and a learning rate for its own update. Training across episodes learns the initial matrix. Each rank-one update changes how the matrix processes the next input.

[Published paper](https://proceedings.mlr.press/v162/irie22b.html) · [Paper](https://arxiv.org/abs/2202.05780) · [Code](https://github.com/IDSIA/modern-srwm) · [Research profile](https://weightspaceprogramming.tech/research/srwm/)

### [Metalearning Continual Learning Algorithms](https://arxiv.org/abs/2312.00276)

Kazuki Irie, Róbert Csordás, Jürgen Schmidhuber.

TMLR 2025 · 2023-12-01

A network learns to retain earlier tasks as it learns new ones. Each labeled example updates a self-referential weight matrix. After each task, training tests every task seen so far. The matrix classifies images from earlier tasks without replaying past examples.

[Paper](https://arxiv.org/abs/2312.00276) · [Code](https://github.com/IDSIA/automated-cl) · [Research profile](https://weightspaceprogramming.tech/research/metalearning-continual-learning/)

### [nesformer: An NES CPU compiled into the weights of a stock Qwen3.5 model](https://github.com/dbreunig/nesformer)

Drew Breunig.

GitHub · 2026-10-30

nesformer implements the NES 6502 processor in a Qwen3.5 network. Registers, RAM and cartridge data occupy rows of recurrent memory. Qwenputer’s compiler computes every weight. The network emits the instruction trace. Host software draws frames and reads controller input.

[Code](https://github.com/dbreunig/nesformer) · [Research profile](https://weightspaceprogramming.tech/research/nesformer/)

### [Twig: A Weight-Space Programming Language](https://github.com/k-oconnor/WSPL/tree/main/paper)

Kevin O’Connor, Mohammad Askari, Daniel Song, Guang Cheng.

Working paper · 2026-12-21

Twig programs build neural networks or edit existing weights. One loop sets 128 different neuron thresholds as Twig builds the network. GPT-6 Astra revised a 9×9 Go program using results against two practice opponents. The resulting transformer won 4,081 of 6,000 games against three new opponents.

[Paper](https://github.com/k-oconnor/WSPL/tree/main/paper) · [Code](https://github.com/k-oconnor/WSPL) · [Data and experiment artifacts](https://github.com/k-oconnor/WSPL/releases/tag/evidence-2026-12-21) · [Research profile](https://weightspaceprogramming.tech/research/twig/)

### [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)

Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen.

ICLR 2022 · 2021-06-17

LoRA adapts a frozen model to a new task. Two small matrices multiply to form a low-rank update. Training adjusts both matrices on task examples. At inference, the update can merge into the base weights.

[Paper](https://arxiv.org/abs/2106.09685) · [Full text](https://arxiv.org/html/2106.09685v2) · [Code](https://github.com/microsoft/LoRA) · [Research profile](https://weightspaceprogramming.tech/research/lora/)

## Trained compilers and weight generators

### [HyperNetworks](https://arxiv.org/abs/1609.09106)

David Ha, Andrew Dai, Quoc V. Le.

ICLR 2017 · 2016-09-27

Uses one neural network to generate the weights of another.

[Paper](https://arxiv.org/abs/1609.09106) · [Research profile](https://weightspaceprogramming.tech/research/hypernetworks/)

### [Learning to Generate Task-Specific Adapters from Task Description](https://aclanthology.org/2021.acl-short.82/)

Qinyuan Ye, Xiang Ren.

ACL-IJCNLP 2021 · 2021-01-02

Introduces Hypter, which generates adapters from natural-language task descriptions.

[Published paper](https://aclanthology.org/2021.acl-short.82/) · [Paper](https://arxiv.org/abs/2101.00420) · [Code](https://github.com/INK-USC/hypter) · [Research profile](https://weightspaceprogramming.tech/research/hypter/)

### [HyperTuning: Toward Adapting Large Language Models without Back-propagation](https://proceedings.mlr.press/v202/phang23a.html)

Jason Phang, Yi Mao, Pengcheng He, Weizhu Chen.

ICML 2023 · 2022-11-22

Produces task-specific parameters for a frozen language model from a few demonstrations.

[Published paper](https://proceedings.mlr.press/v202/phang23a.html) · [Paper](https://arxiv.org/abs/2211.12485) · [Research profile](https://weightspaceprogramming.tech/research/hypertuning/)

### [HINT: Hypernetwork Instruction Tuning for Efficient Zero- & Few-Shot Generalisation](https://aclanthology.org/2023.acl-long.631/)

Hamish Ivison, Akshita Bhagia, Yizhong Wang, Hannaneh Hajishirzi, Matthew Peters.

ACL 2023 · 2022-12-20

Turns instructions and examples into reusable prefixes, adapters, and encoded instruction representations.

[Published paper](https://aclanthology.org/2023.acl-long.631/) · [Paper](https://arxiv.org/abs/2212.10315) · [Research profile](https://weightspaceprogramming.tech/research/hint/)

### [Generative Adapter: Contextualizing Language Models in Parameters with A Single Forward Pass](https://proceedings.iclr.cc/paper_files/paper/2025/hash/447708674d7f30492ca5338b36b07d0c-Abstract-Conference.html)

Tong Chen, Hao Fang, Patrick Xia, Xiaodong Liu, Benjamin Van Durme, Luke Zettlemoyer, Jianfeng Gao, Hao Cheng.

ICLR 2025 · 2024-11-08

Generative Adapter turns document passages, demonstrations or conversation history into low-rank adapters for a frozen language model. On StreamingQA with 512 tokens of context, Mistral-7B scored 51.5 F1 with the adapter and 47.2 with in-context prompting.

[Published paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/447708674d7f30492ca5338b36b07d0c-Abstract-Conference.html) · [Full text](https://arxiv.org/html/2411.05877v1) · [Code](https://github.com/chentong0/generative-adapter) · [Research profile](https://weightspaceprogramming.tech/research/generative-adapter/)

### [Text-to-LoRA: Instant Transformer Adaption](https://proceedings.mlr.press/v267/charakorn25a.html)

Rujikorn Charakorn, Edoardo Cetin, Yujin Tang, Robert Tjarko Lange.

ICML 2025 · 2025-06-06

Uses a hypernetwork to generate LoRA adapters from task descriptions.

[Published paper](https://proceedings.mlr.press/v267/charakorn25a.html) · [Paper](https://arxiv.org/abs/2506.06105) · [Code](https://github.com/SakanaAI/text-to-lora) · [Model checkpoints](https://huggingface.co/SakanaAI/text-to-lora) · [Research profile](https://weightspaceprogramming.tech/research/text-to-lora/)

### [Code2LoRA: Hypernetwork-Generated Adapters for Code Language Models under Software Evolution](https://arxiv.org/abs/2606.06492)

Liliana Hotsko, Yinxi Li, Yuntian Deng, Pengyu Nie.

arXiv · 2026-06-04

Trains a hypernetwork to generate repository-specific LoRA adapters from source code and update them as commits arrive.

[Paper](https://arxiv.org/abs/2606.06492) · [Full text](https://arxiv.org/html/2606.06492v2) · [Research profile](https://weightspaceprogramming.tech/research/code-to-lora/)

### [Program-as-Weights: A Programming Paradigm for Fuzzy Functions](https://arxiv.org/abs/2607.02512)

Wentao Zhang, Liliana Hotsko, Woojeong Kim, Pengyu Nie, Stuart Shieber, Yuntian Deng.

NeurIPS 2026 · 2026-07-02

Proposes fuzzy-function programming: compile a natural-language function specification into a neural program, then reuse it locally. Establishes a compiler–interpreter interface and releases FuzzyBench.

[Paper](https://arxiv.org/abs/2607.02512) · [Official Python SDK](https://github.com/programasweights/programasweights-python) · [SDK reference](https://programasweights.readthedocs.io/en/latest/api-reference/python-sdk/) · [Original full text](https://arxiv.org/html/2607.02512v1) · [Project](https://programasweights.com) · [Demo](https://programasweights.com/playground) · [Official local compiler](https://github.com/programasweights/compiler) · [Current full text](https://arxiv.org/html/2607.02512v2) · [Standard compiler checkpoint](https://huggingface.co/programasweights/paw-4b-qwen3-0.6b) · [Compact compiler checkpoint](https://huggingface.co/programasweights/paw-4b-gpt2) · [Qwen3-0.6B interpreter](https://huggingface.co/programasweights/Qwen3-0.6B-GGUF-Q6_K) · [GPT-2 interpreter](https://huggingface.co/programasweights/GPT2-GGUF-Q8_0) · [FuzzyBench verified evaluation data](https://huggingface.co/datasets/yuntian-deng/fuzzy_bench_verified) · [FuzzyBench train, validation and test data](https://huggingface.co/datasets/wtzhang-nlp/fuzzy_bench) · [Research profile](https://weightspaceprogramming.tech/research/program-as-weights/)

### [Compile by Training: Turning Natural-Language Specifications into Local Neural Functions](https://aclanthology.org/2026.emnlp-demos.78/)

Yuntian Deng, Pengyu Nie, Stuart Shieber.

EMNLP 2026 System Demonstrations · 2026-09-03

Compiles a function description into a reusable local program by generating training examples and optimizing an adapter.

[Paper](https://aclanthology.org/2026.emnlp-demos.78/) · [Code](https://github.com/programasweights/compile-by-training) · [Original full text](https://arxiv.org/html/2609.04199v1) · [Research profile](https://weightspaceprogramming.tech/research/compile-by-training/)

### [program-as-weights-github (independent reimplementation)](https://github.com/NatBrian/program-as-weights-github)

NatBrian.

GitHub · 2026-07-13

NatBrian reimplements Program-as-Weights for tasks on GitHub issues and pull requests. A .pawgh directory stores the text program and adapter. Qwen3-0.6B loads them to process new inputs offline.

[Code](https://github.com/NatBrian/program-as-weights-github) · [PAW citation](https://github.com/NatBrian/program-as-weights-github/blob/19f8d877de1fe0c6f1e6e70b3293387f6488b9f6/CITATION.cff) · [Research profile](https://weightspaceprogramming.tech/research/paw-github-functions/)

### [Compiling Agentic Workflows into LLM Weights: Near-Frontier Quality at Two Orders of Magnitude Less Cost](https://arxiv.org/abs/2605.22502)

Simon Dennis, Rivaan Patil, Kevin Shabahang, Hao Guo.

arXiv · 2026-05-22

A teacher model follows a workflow diagram to generate training dialogues. Each workflow gets its own fine-tuned language model. For travel booking, the authors fine-tuned all weights of Qwen2.5-3B on 1,912 dialogues. The trained model follows the procedure without seeing the diagram.

[Paper](https://arxiv.org/abs/2605.22502) · [Full text](https://arxiv.org/html/2605.22502v1) · [Research profile](https://weightspaceprogramming.tech/research/compiling-agentic-workflows/)

### [Frames2LoRA: Parametric Video Internalization for Vision-Language Models](https://arxiv.org/abs/2606.04351)

Manan Suri, Sarvesh Baskar, Dinesh Manocha.

arXiv · 2026-06-03

Frames2LoRA stores a video in a reusable LoRA adapter for a vision-language model. A frozen SmolVLM2 encodes the frames. A Perceiver hypernetwork converts its layer activations into LoRA weights.

[Paper](https://arxiv.org/abs/2606.04351) · [Full text](https://arxiv.org/html/2606.04351v2) · [Code](https://github.com/frames2lora/Frames2LoRA) · [Research profile](https://weightspaceprogramming.tech/research/frames2lora/)

### [Video-as-Weights: Compiling a Video Once into Parametric and Token Memory](https://arxiv.org/abs/2611.28221)

Wentao Zhang, Ian Miao, Chen Qu, Bill Bi, Donna Schut, Yuntian Deng, Yale Song.

arXiv · 2026-11-20

A compiler watches a video once and generates LoRA weights and optional prefix tokens for a frozen vision-language model. Video-as-Weights adapts PAW’s compiler–interpreter design to video. The compiler reads the video before seeing any questions.

[Paper](https://arxiv.org/abs/2611.28221) · [Full text](https://arxiv.org/html/2611.28221v2) · [PAW citation](https://arxiv.org/html/2611.28221v2#S3.SS1.SSS0.Px1.p1) · [Research profile](https://weightspaceprogramming.tech/research/video-as-weights/)

### [Latent Merger: Latent-Space Composition of Hypernetwork-Generated LoRAs](https://arxiv.org/abs/2611.33048)

Yanlai Yang, Minki Kang, Divyam Madaan, Sung Ju Hwang, Mengye Ren.

NeurIPS 2026 · 2026-11-24

Latent Merger combines several documents into one fixed-rank LoRA adapter for a frozen language model. On two-document SQuAD with Doc-to-LoRA, Latent Merger scored 50.7 F1. Averaging the encodings scored 47.6 and compressing the combined adapters with SVD scored 48.5.

[Paper](https://arxiv.org/abs/2611.33048) · [Full text](https://arxiv.org/html/2611.33048v1) · [Project](https://agenticlearning.ai/latent-merger/) · [Code](https://github.com/agentic-learning-ai-lab/latent-merger) · [Research profile](https://weightspaceprogramming.tech/research/latent-merger/)

### [Proposal2Adapter: Aggregating Instance-Conditioned Low-Rank Updates for Few-Shot Test-Time Domain Adaptation](https://arxiv.org/abs/2611.38292)

Adhitya Kamakshidasan, Xiaoya Tang, Tolga Tasdizen.

arXiv · 2026-11-27

Proposal2Adapter uses a trained hypernetwork to turn a few unlabeled examples from a new domain into one adapter. It either averages the low-rank weight updates proposed for individual examples or averages their encodings before generating the weights. Training episodes use labeled examples from source domains. The adapter handles new images or robot tasks without further training.

[Paper](https://arxiv.org/abs/2611.38292) · [Full text](https://arxiv.org/html/2611.38292v2) · [Research profile](https://weightspaceprogramming.tech/research/proposal2adapter/)

### [Beyond Feature Space: Semantic-to-Parameter Generation for Zero-Shot Skeleton-based Action Recognition](https://arxiv.org/abs/2612.01155)

Jianan Li, Shaoxin Wu, Yangtao Zhou, Zhifu Zhao, Hua Chu, Zhongkai Xie, Gairui Bai, Yang Li, Boxun Fu, Fu Li.

arXiv · 2026-12-02

A diffusion model converts an action description into weights for a text adapter. A learned mapping turns those weights into a second adapter for sequences of body joint positions. The classifier uses both adapters to recognize actions for which it has seen no training sequences.

[Paper](https://arxiv.org/abs/2612.01155) · [Full text](https://arxiv.org/html/2612.01155v1) · [Research profile](https://weightspaceprogramming.tech/research/semantic-to-parameter-action-recognition/)

### [Dense-Prompt-Guided Adaptation of the Segment Anything Model for Fully Automatic Multiple Sclerosis Lesion Segmentation](https://arxiv.org/abs/2612.01435)

Shideh Maleki, Mohammad Reza Mohammadi, Mohsen Soryani.

arXiv · 2026-12-02

HyPAdapter generates projection weights from query tokens in the mask decoder of the Segment Anything Model. On MSSEG 2016 MRI slices containing lesions, adding HyPAdapter to the model with dense guidance and standard adapters raised the mean Dice score from 61.62% to 71.49%.

[Paper](https://arxiv.org/abs/2612.01435) · [Full text](https://arxiv.org/html/2612.01435v1) · [Research profile](https://weightspaceprogramming.tech/research/dense-prompt-hypadapter/)

### [SWAGE: Program-as-Weights in the browser](https://huggingface.co/naklitechie/swage-models)

naklitechie.

Hugging Face

SWAGE runs the Program-as-Weights compiler in a browser. It turns a function description into a LoRA adapter for Qwen3-0.6B. Three downloadable adapters classify customer replies, detect irreversible actions, and decide whether an agent action should proceed, wait for approval or be blocked.

[Model weights](https://huggingface.co/naklitechie/swage-models) · [Browser demo](https://swage.naklitechie.com/) · [Research profile](https://weightspaceprogramming.tech/research/swage-browser/)

### [LoRAception: Predicting and Composing LoRAs for Content-Preserving Style Transfer](https://arxiv.org/abs/2612.04654)

Oğuz Kağan Hitit, Hakan Çapuk, İdil Görgülü, Damla Görgülü, Erkut Erdem, Aykut Erdem.

arXiv · 2026-12-04

LoRAception predicts separate adapters for the content of one image and the style of another. The two adapters can be saved and recombined to render new image pairs without retraining.

[Paper](https://arxiv.org/abs/2612.04654) · [Full text](https://arxiv.org/html/2612.04654v1) · [Research profile](https://weightspaceprogramming.tech/research/loraception/)

### [FastLVU: Fast Long-Video Understanding via Parametric Memory Retrieval](https://arxiv.org/abs/2612.06169)

Chuiyun Wu, Pengfei Chen, Lingxi Xie, Xinyue Huo, Jiannan Ge, Kaiwen Duan, Jincheng Yang, Jiemin Fang, Xinggang Wang, Wenyu Liu, Qi Tian.

arXiv · 2026-12-04

FastLVU encodes a long video once. For each question, it generates a LoRA adapter per segment and ranks the segments by the probability the model assigns to the question with each adapter. The original vision-language model answers using 64 frames from the selected segments.

[Paper](https://arxiv.org/abs/2612.06169) · [Full text](https://arxiv.org/html/2612.06169v1) · [Research profile](https://weightspaceprogramming.tech/research/fastlvu/)

### [Predicting Steering Vectors and Adapter Weights for Few-Shot Author-Style Transfer](https://aclanthology.org/2026.wnut-1.17/)

Leonard Popp, Danni Liu, Supriti Sinhamahapatra, Jan Niehues.

W-NUT workshop at EMNLP 2026 · 2026-10-05

A hypernetwork reads a few scientific abstracts by one author and predicts a LoRA adapter for writing new abstracts in that author’s style. The authors compare the adapter with steering vectors and fine-tuning, measuring both style imitation and fluency on previously unseen authors.

[Paper](https://aclanthology.org/2026.wnut-1.17/) · [Full text](https://arxiv.org/html/2610.03163v2) · [Code](https://github.com/MadnessOverflow/scientific-style-gen) · [Research profile](https://weightspaceprogramming.tech/research/few-shot-author-style-adapters/)

### [Parametric Retrieval-Augmented Generation using Latent Routing of LoRA Adapters](https://arxiv.org/abs/2511.17044)

Zhan Su, Fengran Mo, Jinghan Zhang, Yuchen Hui, Jiaao Sun, Jian-Yun Nie.

IEEE BigData 2026 · 2025-11-24

Poly-PRAG trains a shared bank of LoRA adapters and learns which mixture represents each document. When a question retrieves several documents, the model combines their adapter mixtures to answer it.

[Paper](https://arxiv.org/abs/2511.17044) · [Full text](https://arxiv.org/html/2511.17044v3) · [Code](https://github.com/shuishen112/poly-prag-encoding) · [IEEE BigData 2026](https://bigdataieee.org/BigData2026/assets/docs/ieee-bigdata-2026-program-schedule.pdf?v=20261125-latest#page=26) · [Research profile](https://weightspaceprogramming.tech/research/poly-prag/)

### [WASP: Continual Weight Adaptation for Streaming LLM Personalization](https://arxiv.org/abs/2611.30134)

Linxi Xie, Chonghua Liao, Mengxuan Wu, Jiaxin Lin, Guandao Yang, Zhangyang Wang, Kai Wang.

arXiv · 2026-11-24

WASP learns to generate personal LoRA adapters from a user’s interaction history. After each new interaction, it updates a fixed-size user representation and generates new adapter weights without rereading earlier interactions.

[Paper](https://arxiv.org/abs/2611.30134) · [Full text](https://arxiv.org/pdf/2611.30134v2) · [Research profile](https://weightspaceprogramming.tech/research/wasp-streaming-personalization/)

### [Towards Autoregressive Neural Network Parameter Generation](https://arxiv.org/abs/2611.25538)

Bedionita Soro, Bruno Andreis, Song Chong, Sung Ju Hwang.

Transactions on Machine Learning Research (2026) · 2025-04-02

IGPG generates networks and LoRA adapters as sequences of discrete weight tokens. Task examples or descriptions and architecture information condition an autoregressive generator; a decoder converts its tokens into parameter tensors. A Gumbel VQ-VAE learns to quantize pretrained parameters, then a transformer learns to predict the resulting code sequences. Decoded weights instantiate networks or adapters. Transfer experiments use generated weights as initializations for further adaptation.

[Paper](https://arxiv.org/abs/2611.25538) · [Full text](https://arxiv.org/html/2611.25538v1) · [Original preprint](https://arxiv.org/abs/2504.02012) · [Research profile](https://weightspaceprogramming.tech/research/igpg/)

### [Parametric Skills](https://arxiv.org/abs/2606.30015)

Xuan Zhao, Haonan He, Qingyu Yang, Minglei Li, Zelin Tan, Bo Wan, Jingqi Ye, Chen Zhang, Shuyue Hu, Peng Ye.

arXiv · 2026-06-29

Turns textual skills into reusable LoRA adapters for language-model agents. A frozen text encoder and a trained hypernetwork map a skill description to adapter weights. The hypernetwork starts from SHINE pretraining and learns from skill reconstruction and agent trajectories, including trajectories with a coding harness. Agents execute tasks without the skill document in their prompt. Feedback revises the skill text, which generates a new adapter.

[Paper](https://arxiv.org/abs/2606.30015) · [Full text](https://arxiv.org/html/2606.30015v2) · [Research profile](https://weightspaceprogramming.tech/research/parametric-skills/)

### [Encode Once, Answer Many: Internalizing Context via Parametric Flow](https://arxiv.org/abs/2610.38356)

Xinhao Zhong, Mengxuan Wu, Chonghua Liao, Linxi Xie, Ruicheng Feng, Kangqiao Xu, Yanpei Guo, Hao Tan, Jiaxin Hong, Jason Li, Panpan Zhang, Ziheng Qin, Qinglin Lu, Yuzhang Shang, Tongliang Liu, Damian Borth, Haggai Maron, Yongxiang Hua, Zhixiang Wei, Jian Hu, Yunfei Wu, Xing Sun, Xin Li, Haoyu Cao, Zhangyang Wang, Kai Wang.

arXiv · 2026-10-28

CLIK encodes a document into a LoRA adapter so a frozen language model answers later questions without rereading the document. A learned mixture of encoder layers feeds a transformer that generates LoRA matrices for the interpreter’s MLP layers. The generator learns from document–question pairs by matching the output distribution of the frozen model given the document. One adapter serves repeated questions about the same document. Experiments use a Qwen3-4B interpreter and rank-16 adapters.

[Paper](https://arxiv.org/abs/2610.38356) · [Full text](https://arxiv.org/html/2610.38356v2) · [Code](https://github.com/Cypher-Bruce/CLIK) · [Research profile](https://weightspaceprogramming.tech/research/clik/)

### [vSFT: Learning to Verbally Tune Agents at Test Time](https://arxiv.org/abs/2611.34440)

Qishuai Wen, Rui Chen, Haiwen Li, Zhiyuan Huang, Qiwen Gu, Bingjie Gao, Geng Li, Jing Tang, Xiangxiang Chu, Chun-Guang Li.

arXiv · 2026-11-25

vSFT turns natural-language feedback on failed agent trials into replacement LoRA adapters. A hypernetwork takes instructions, demonstrations and accumulated verbal feedback to generate the next trial’s adapter. A pretrained Doc-to-LoRA hypernetwork is fine-tuned on successful agent trajectories while the Qwen3-4B agent remains frozen. Each trial replaces the adapter without test-time gradients. Experiments allow up to ten trials; successful task adapters are merged for cross-task reuse.

[Paper](https://arxiv.org/abs/2611.34440) · [Full text](https://arxiv.org/html/2611.34440v1) · [Research profile](https://weightspaceprogramming.tech/research/vsft/)

### [Theta: A Foundation Model of Neural Networks](https://arxiv.org/abs/2612.25075)

Boris Knyazev, Urban Lutz, Damian Falk, David Jin, Aron Asefaw, Léo Meynent, Moritz Grävinghoff, Tobias Ettling, Konstantinos Tzevelekakis, Rico Städeli, Damian Borth.

Weight Space Labs technical blog · 2026-12-08

Weight autoencoder trained on 50,000 networks, with 200M, 1B and 3B parameter releases. Encode existing weights into latent tokens, then decode a reconstructed network. Reconstruction and variational losses train the autoencoder. Refinement matches original weights; task optimization updates latents through the frozen decoder. Load the decoded weights into the target architecture for ordinary inference.

[Article](https://weightspacelabs.ai/theta/) · [Paper](https://arxiv.org/abs/2612.25075) · [Code](https://github.com/weightspacelabs/theta) · [Model](https://huggingface.co/weightspacelabs/theta-200M) · [Research profile](https://weightspaceprogramming.tech/research/theta/)

### [WeightCLIP: Aligning Datasets and Models for Weight Space Learning](https://arxiv.org/abs/2607.03551)

Aron Asefaw, Konstantinos Tzevelekakis, Damian Falk, Léo Meynent, Damian Borth.

ICML 2026 · 2026-07-03

Aligns network weights with training datasets to retrieve, generate and refine models from example data. Encode a target dataset, map its embedding to latent weight tokens and decode network parameters. Weight reconstruction, dataset classification and contrastive alignment train the encoders. Refine generated latents through the frozen decoder using target-task loss. Run the generated or fine-tuned network on new examples.

[Paper](https://arxiv.org/abs/2607.03551) · [Code](https://github.com/HSG-AIML/WeightCLIP) · [Research profile](https://weightspaceprogramming.tech/research/weightclip/)

### [GeoSANE: Learning Geospatial Representations from Models, Not Data](https://arxiv.org/abs/2603.23408)

Joëlle Hanna, Damian Falk, Stella X. Yu, Damian Borth.

CVPR 2026 · 2026-03-24

Generates remote-sensing networks from a weight autoencoder trained on 103 models. Encode an existing network, sample nearby latent tokens and decode candidate weights. Reconstruction and contrastive losses train the autoencoder. Select three of ten generated candidates and fine-tune them on the target task. Use the saved networks for image classification, segmentation or object detection.

[Paper](https://arxiv.org/abs/2603.23408) · [Code](https://github.com/HSG-AIML/GeoSANE) · [Project](https://hsg-aiml.github.io/GeoSANE/) · [Research profile](https://weightspaceprogramming.tech/research/geosane/)

### [Towards Scalable and Versatile Weight Space Learning](https://arxiv.org/abs/2406.09997)

Konstantin Schürholt, Michael W. Mahoney, Damian Borth.

ICML 2024 · 2024-06-14

Sequential weight autoencoder that embeds networks and generates parameters for new models. Tokenize weights in windows; sample latent tokens from a distribution fitted to example networks. Reconstruction and contrastive losses train the encoder and decoder. Generated models are ranked by task performance; fine-tuning adapts their weights. Decode latent tokens into a complete network and execute it with its original architecture.

[Paper](https://arxiv.org/abs/2406.09997) · [Code](https://github.com/HSG-AIML/SANE) · [Research profile](https://weightspaceprogramming.tech/research/sane/)

### [JEPAWG: Interpretable Hypernetworks for Weight-Space Physics](https://arxiv.org/abs/2607.07127)

Tobias Göbel, Julian R. Ebelt, Zier Mensch, Mathis Gerdes, Miranda C. N. Cheng.

NeurIPS 2026 · 2026-07-08

Generates physics networks from numerical system parameters and uses weight geometry to locate phase transitions. Map coupling constants or dynamical-system parameters through a learned latent representation to network weights. Fit joint weight and parameter embeddings, freeze them, then train a weight-reconstruction decoder. Generated networks sample lattice fields or forecast dynamical systems; weight derivatives expose bifurcations.

[Paper](https://arxiv.org/abs/2607.07127) · [Research profile](https://weightspaceprogramming.tech/research/jepawg/)

### [SuperDynamics: Learning Implicit Policies as Continuous-Time Action Functions](https://arxiv.org/abs/2612.12251)

Youchao Zhang, Wenqun Wang, Bingye Chen, Xinyi Xie, Xiuxiu Zhang, Zechen Wang, Hongfei Niu, Yiyu Ren, Houlong Xiong, Youzhang He, Ziyang Liu, Fanghao Wang, Antian Zhao, Peisen Jia, Ruimeng Yang, Junchi Ma, Zhenqi Qiu, Naiting Zhong, Travis Davies, Hao Dong, Qian Zhu, Ran Cheng.

arXiv · 2026-12-08

SuperDynamics generates a function that maps time to robot commands. A vision-language model guides low-rank changes to the function’s weights. Trajectory errors train the generator and the vision-language model together. The servo samples the function at each control step until the next plan.

[Paper](https://arxiv.org/abs/2612.12251) · [Research profile](https://weightspaceprogramming.tech/research/superdynamics/)

### [In-Context Adapter Generation for Compositional Generalization in Large Audio Language Models](https://arxiv.org/abs/2610.34413)

Yiwei Guo, Siqi Huang, Bohan Li, Jing Peng, Hankun Wang, Zhihan Li, Kai Yu.

AAAI 2027 · 2026-10-25

T2L-ICAG generates LoRA adapters for audio tasks from written instructions. A hypernetwork reads the instruction tokens with separate queries for each layer. Training on audio tasks updates the hypernetwork and freezes the audio model. On combined tasks with Kimi-Audio, the mean relative score is 98.35 for T2L-ICAG and 92.02 for fixed rank-4 LoRA. The best result on each metric scores 100.

[Paper](https://arxiv.org/abs/2610.34413) · [Code](https://github.com/cantabile-kwok/T2L-ICAG) · [Research profile](https://weightspaceprogramming.tech/research/t2l-icag/)

### [Compliance2LoRA: Personalizable On-Demand Safety Alignment on Arbitrary Policy Subsets via Hypernetwork-Generated LoRA Adapters](https://arxiv.org/abs/2607.27594)

Pankayaraj Pathmanathan, Furong Huang.

NeurIPS 2026 BiAlign Workshop · 2026-07-30

Compliance2LoRA turns selected safety rules into one LoRA adapter. An attention mask selects the rules to combine. Examples and preference pairs train the generator while the language model stays frozen. Changing the rules generates a new adapter shared across layers.

[Paper](https://arxiv.org/abs/2607.27594) · [Code](https://github.com/pankayaraj/Compliance2LoRA) · [Research profile](https://weightspaceprogramming.tech/research/compliance2lora/)

### [On-the-fly Weight Generation: A Hypernetwork Proof of Concept on ARC-1D](https://arxiv.org/abs/2610.00820)

Fabio J. Fehr, Philip Torr.

NeurIPS 2026 Workshop on Neural Network Artifacts as a New Data Modality · 2026-09-30

A hypernetwork turns ARC-1D examples into a small Transformer. Input and output pairs specify the rule. The two networks share the token embedding. Training scores the generated model on demonstrations and new examples. On unseen rules, omitting the task ID raises exact matches from 0.29% to 9.14%.

[Paper](https://arxiv.org/abs/2610.00820) · [Code](https://github.com/FJFehr/on-the-fly-models) · [Research profile](https://weightspaceprogramming.tech/research/arc-1d-weight-generation/)

### [Zhyper: Factorized Hypernetworks for Conditioned LLM Fine-Tuning](https://arxiv.org/abs/2510.19733)

Mohamed Hesham Ibrahim Abdalla, Zhipin Wang, Christian Frey, Steffen Eger, Josif Grabocka.

arXiv · 2025-10-22

Zhyper adapts a language model by changing the matrix between two LoRA factors. A hypernetwork maps a task description to a diagonal or dense matrix. Training learns the shared factors and the generator together. The resulting update changes the attention queries and values.

[Paper](https://arxiv.org/abs/2510.19733) · [Code](https://github.com/machinelearningnuremberg/Zhyper) · [Research profile](https://weightspaceprogramming.tech/research/zhyper/)

### [Microfitting: Continual Learning via Cached Test-Time Training](https://arxiv.org/abs/2611.20258)

Nick Ryan, Peter A. Devine, Ben Sirb, Hannah Sansford, Alex Chiocchi.

arXiv · 2026-11-15

Microfitting saves one LoRA adapter per document for repeated questions. A hypernetwork generates the initial adapters for ten documents at a time. Synthetic questions and answers train a copy of the hypernetwork for one epoch. Each answer uses the saved adapter and the document in the prompt.

[Paper](https://arxiv.org/abs/2611.20258) · [Research profile](https://weightspaceprogramming.tech/research/microfitting/)

### [Weight space programming may not be what you think](https://www.alphaxiv.org/abs/2612.can-an-ai-model-learn-to-write-the-weights-of-another-ai-model)

Arman Hatami, Romina Aalishah, Ilya E. Monosov.

alphaXiv · 2026-12-08

Hatami and colleagues teach Qwen2.5-1.5B to write network weights from a task description. The tests cover formulas and rules that track past events. One model learns from descriptions paired with their target weights. The other gets the same descriptions with the weights shuffled. The first solves all 400 new tasks and the second solves none. Both fail all five tests on each of two harder WEBench tasks.

[Article](https://www.alphaxiv.org/abs/2612.can-an-ai-model-learn-to-write-the-weights-of-another-ai-model) · [Research profile](https://weightspaceprogramming.tech/research/matched-weight-pairs/)

### [AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn](https://arxiv.org/abs/2610.40757)

Daniel Levine, David van Dijk, Kenneth Kay.

arXiv · 2026-10-29

AutoHebb learns when to change its own weights. A controller reads neural activity and feedback. Meta-learning sets the fixed weights of the network and controller. During a task, the controller regulates local Hebbian updates.

[Paper](https://arxiv.org/abs/2610.40757) · [Full text](https://arxiv.org/html/2610.40757v1) · [Research profile](https://weightspaceprogramming.tech/research/autohebb/)

### [Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation](https://arxiv.org/abs/2403.15356)

Zhitong Xiong, Yi Wang, Fahong Zhang, Adam J. Stewart, Joëlle Hanna, Damian Borth, Ioannis Papoutsis, Bertrand Le Saux, Gustau Camps-Valls, Xiao Xiang Zhu.

arXiv · 2024-03-22

DOFA adapts a vision transformer to different satellite sensors. A hypernetwork maps each spectral band’s wavelength to input projection weights. Pretraining combines masked image reconstruction and distillation. The same backbone processes images with different numbers of bands.

[Paper](https://arxiv.org/abs/2403.15356) · [Full text](https://arxiv.org/html/2403.15356v3) · [Code](https://github.com/zhu-xlab/DOFA) · [Research profile](https://weightspaceprogramming.tech/research/dofa/)

### [PureByte: SLMs Are the Future](https://zenodo.org/records/23020056)

Pablo Sirvent Jiménez.

Zenodo · 2026-09-28

PureByte trains a small byte-level model for each task. In Vibe Training, a coding agent turns a task description into labeled examples and tests. Each model trains from scratch and fits in a single file of 1 to 29 MiB. One model flags personal data for redaction on a CPU.

[Paper](https://zenodo.org/records/23020056) · [Full text](https://zenodo.org/records/23020056/files/PureByte-SLMs-Are-the-Future.pdf) · [Code](https://github.com/purebyte-ai/purebyte) · [Training code](https://github.com/purebyte-ai/purebyte-train) · [Research profile](https://weightspaceprogramming.tech/research/purebyte/)

### [Probing ProgramAsWeights: text programs vs. the image path](https://github.com/magicalcatboss/paw-multimodal-probe)

Yingxuan Wang.

GitHub · 2026-12-14

Wang compares five compiled functions with direct prompting on Qwen3-0.6B. The tasks include repairing JSON and converting durations to minutes. PAW generates a LoRA adapter for each English function description. On 47 inputs, the compiled functions gave 38 correct answers and direct prompting gave 14.

[Code](https://github.com/magicalcatboss/paw-multimodal-probe) · [Data and experiment artifacts](https://github.com/magicalcatboss/paw-multimodal-probe/blob/main/results/hard_results.json) · [Research profile](https://weightspaceprogramming.tech/research/paw-multimodal-probe/)

### [Doc-to-LoRA: Learning to Instantly Internalize Contexts](https://proceedings.mlr.press/v306/charakorn26a.html)

Rujikorn Charakorn, Edoardo Cetin, Shinnosuke Uesaka, Robert Tjarko Lange.

ICML 2026 · 2026-02-13

Doc-to-LoRA turns a document into a reusable adapter. A hypernetwork reads the frozen model’s activations and generates LoRA weights. Training teaches the hypernetwork to match the predictions the model makes with the document in context. The model answers new questions without rereading the document.

[Paper](https://proceedings.mlr.press/v306/charakorn26a.html) · [Code](https://github.com/SakanaAI/doc-to-lora) · [Research profile](https://weightspaceprogramming.tech/research/doc-to-lora/)

### [Skill-to-LoRA: From Using Skills to Learning Behaviors for Token-Efficient LLM Agents](https://arxiv.org/abs/2606.16769)

Tianyi Zhang, Zhonghao Qi.

arXiv · 2026-06-15

Skill-to-LoRA trains one adapter per agent skill. A teacher follows SKILL.md to generate examples. Training updates LoRA weights on the teacher’s responses, keeping the base model frozen. The agent loads the adapter by skill ID and leaves the instructions out of the prompt.

[Paper](https://arxiv.org/abs/2606.16769) · [Research profile](https://weightspaceprogramming.tech/research/skill-to-lora/)

### [Circuit-HyperNet: Learning to Generate Weight Updates from Model Circuits](https://hitzjq.github.io/Circuit-HyperNet-Blog/Circuit-HyperNet.pdf)

Junqi Zhang, Jie Fu.

Technical report · 2026-11-27

Circuit-HyperNet generates a LoRA adapter for a second attempt at a problem. It reads the question and a graph of how features influenced the first answer. Reference answers train the generator while the base model stays frozen. On four Lean tasks, adding the graph raised first-tactic accuracy from 68.78% to 71.14%.

[Paper](https://hitzjq.github.io/Circuit-HyperNet-Blog/Circuit-HyperNet.pdf) · [Project](https://hitzjq.github.io/Circuit-HyperNet-Blog/) · [Code](https://github.com/Veri-Safe/circuit-hypernet) · [Original report](https://zenodo.org/records/24566714) · [Research profile](https://weightspaceprogramming.tech/research/circuit-hypernet/)

### [MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates](https://arxiv.org/abs/2612.32931)

Chenxu Zhang, Weihan Peng, Pingwei Sun, Jianchao Tan, Han Luo, Xincheng Wei, Jiaxin Guo, Yiyan Peng, Kefeng Zhang, Yuchen Xie, Xunliang Cai.

arXiv · 2026-12-20

MemDelta turns past sessions into a LoRA adapter. A gate controls how much each memory slot changes. The writer learns from answers to later questions. For Qwen3-8B, 352 KiB of memory yields a 36 MiB adapter.

[Paper](https://arxiv.org/abs/2612.32931) · [Full text](https://arxiv.org/html/2612.32931v1) · [Code](https://github.com/Tasselszcx/MemDelta) · [Project](https://tasselszcx.github.io/MemDelta/) · [Model](https://huggingface.co/Tassels-zcx/MemDelta) · [Research profile](https://weightspaceprogramming.tech/research/memdelta/)

### [Continual learning with hypernetworks](https://arxiv.org/abs/1906.00695)

Johannes von Oswald, Christian Henning, Benjamin F. Grewe, João Sacramento.

ICLR 2020 · 2019-06-03

One hypernetwork generates a classifier for each task. A learned vector identifies the task. Training penalizes changes to the weights generated for earlier tasks. Selecting an earlier vector recreates the corresponding classifier.

[Paper](https://arxiv.org/abs/1906.00695) · [PDF](https://arxiv.org/pdf/1906.00695) · [Code](https://github.com/chrhenning/hypercl) · [Research profile](https://weightspaceprogramming.tech/research/continual-hypernetworks/)

### [Instant Personalized Large Language Model Adaptation via Hypernetwork](https://aclanthology.org/2026.acl-long.1081/)

Zhaoxuan Tan, Zixuan Zhang, Haoyang Wen, Zheng Li, Rongzhi Zhang, Pei Chen, Fengran Mo, Zheyuan Liu, Qingkai Zeng, Qingyu Yin, Meng Jiang.

ACL 2026 · 2025-10-18

Profile-to-PEFT turns a user profile into a LoRA adapter. The profile summarizes past interactions and includes relevant examples. The generator learns to predict each user’s later responses. Generating an adapter took 0.57 seconds per user, compared with 20.44 seconds to train one.

[Paper](https://aclanthology.org/2026.acl-long.1081/) · [PDF](https://aclanthology.org/2026.acl-long.1081.pdf) · [Code](https://github.com/TamSiuhin/P2P) · [Research profile](https://weightspaceprogramming.tech/research/profile-to-peft/)

### [Drag-and-Drop LLMs: Zero-Shot Prompt-to-Weights](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e15b6539e6d61aab5dee4593222ba40e-Abstract-Conference.html)

Zhiyuan Liang, Dongwen Tang, Yuhao Zhou, Xuanlei Zhao, Mingjia Shi, Wangbo Zhao, Zekai Li, Peihao Wang, Konstantin Schürholt, Damian Borth, Michael M. Bronstein, Yang You, Zhangyang Wang, Kai Wang.

NeurIPS 2025 · 2025-06-19

DnD generates a LoRA adapter from a batch of prompts. A text encoder represents the prompts. A decoder learns to reconstruct adapters trained on the same tasks. On ARC-Easy, Qwen2.5-0.5B scored 68.6% with DnD. The training adapters averaged 37.5%.

[Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e15b6539e6d61aab5dee4593222ba40e-Abstract-Conference.html) · [PDF](https://proceedings.neurips.cc/paper_files/paper/2025/file/e15b6539e6d61aab5dee4593222ba40e-Paper-Conference.pdf) · [Code](https://github.com/jerryliang24/Drag-and-Drop-LLMs) · [Research profile](https://weightspaceprogramming.tech/research/drag-and-drop-llms/)

### [Parameter-efficient Multi-task Fine-tuning for Transformers via Shared Hypernetworks](https://aclanthology.org/2021.acl-long.47/)

Rabeeh Karimi Mahabadi, Sebastian Ruder, Mostafa Dehghani, James Henderson.

ACL-IJCNLP 2021 · 2021-06-08

HyperFormer++ generates different adapters for each task and layer. It encodes the task, layer and adapter position. The tasks share a hypernetwork trained jointly with these embeddings. On GLUE, T5-Base averaged 86.48 with HyperFormer++ and 84.88 with separate adapters.

[Paper](https://aclanthology.org/2021.acl-long.47/) · [PDF](https://aclanthology.org/2021.acl-long.47.pdf) · [Code](https://github.com/rabeehk/hyperformer) · [Research profile](https://weightspaceprogramming.tech/research/hyperformer/)

### [Learning to Compile Programs to Neural Networks](https://proceedings.mlr.press/v235/weber24b.html)

Logan Weber, Jesse Michel, Alex Renda, Michael Carbin.

ICML 2024 · 2024-07-21

CompNet turns a C function into a neural network that approximates it. A BERT encoder reads the code and a linear layer generates the weights. The compiler learns from the outputs of running C programs. The generated network runs independently and can be fine-tuned with more examples.

[Paper](https://proceedings.mlr.press/v235/weber24b.html) · [PDF](https://raw.githubusercontent.com/mlresearch/v235/main/assets/weber24b/weber24b.pdf) · [Research profile](https://weightspaceprogramming.tech/research/compile-c-to-networks/)

### [NetScribe: Learning to Write Robot Policy Networks from Expert Networks](https://arxiv.org/abs/2612.40615)

Wenzhen Li, Haojian Huang, Xiaofang Wu, Chenxu Zhang, Yunlong Jia, Weitao Ma, Xinjie Zhi, Peiwen Wu, Ming Li, Dongfu Yin.

arXiv · 2026-12-23

NetScribe writes a robot controller from an instruction and scene images. A task-specific update changes a shared policy. The writer learns to predict the weights of expert controllers. The controller reacts to each new frame without calling the writer again.

[Paper](https://arxiv.org/abs/2612.40615) · [Full text](https://arxiv.org/html/2612.40615v1) · [Code](https://github.com/primorLee/NetScribe) · [Project](https://primorlee.github.io/NetScribe/) · [Model](https://huggingface.co/wenqqqq/NetScribe) · [Research profile](https://weightspaceprogramming.tech/research/netscribe/)

## Numerical weight editing and task adaptation

### [RV-WSP: Forward-Only Weight Editing for Ten-Class Visual Recognition](https://arxiv.org/abs/2612.07010)

Haonan Tong, Zheng Pan.

arXiv:2612.07010 · 2026-12-04

RV-WSP fits ten class-answer vocabulary rows to adapt a vision-language model for visual recognition. Each fit uses cached activations from 640 labeled images and 200 separate development images. Ridge regression or a multinomial residual determines the row updates without backpropagating through the base model. The edited model generates complete answers from one image. Tests compare Qwen3.5-0.8B and SmolVLM-256M with their base models and rank-8 LoRA on four datasets.

[Paper](https://arxiv.org/abs/2612.07010) · [Full text](https://arxiv.org/html/2612.07010v1) · [Research profile](https://weightspaceprogramming.tech/research/rv-wsp/)

### [The Surprising Effectiveness of Deleting Weights in LLM Post-Training](https://arxiv.org/abs/2611.10866)

Jack Lu, Zhenbang Yang, Mike Lasby, Tejas Pote, Yani Ioannou, Mengye Ren.

NeurIPS 2026 · 2026-11-07

Deletion Tuning adapts a language model by learning which pretrained weights to set to zero. Task examples or rewards train a binary mask over frozen gate-projection weights. Mask logits are optimized by supervised learning, reinforcement learning or self-distillation. A compressed task mask is applied to the base model for standard inference.

[Paper](https://arxiv.org/abs/2611.10866) · [Full text](https://arxiv.org/html/2611.10866v1) · [Code](https://github.com/agentic-learning-ai-lab/deleting-weights) · [Research profile](https://weightspaceprogramming.tech/research/deletion-tuning/)

### [The Mathematics of Weight-Space Programming](https://zenodo.org/records/23933591)

Miquel Noguer Alonso.

Zenodo · 2026-11-04

An analysis derives weight edits that change target outputs while preserving responses to protected inputs and specified output margins. The editor solves constrained optimization problems for a transformer’s final MLP. Pretrained weights, target changes and protected activations define the edit. Experiments cover 15 small transformers and two GPT-2 checkpoints on CounterFact.

[Paper](https://zenodo.org/records/23933591) · [Full text](https://zenodo.org/api/records/23933591/files/The_Mathematics_of_Weight_Space_Programming.pdf/content) · [Research profile](https://weightspaceprogramming.tech/research/mathematics-weight-space-programming/)

### [SGNE-CC v2: Editing 205 Weight Columns in DeepSeek-R1-Distill-Qwen-1.5B Improves Greedy Accuracy and Reduces Unfinished Responses](https://zenodo.org/records/24398165)

Igor M. Zhuk.

Zenodo · v2.0.0 · 2026-11-20

SGNE-CC v2 rotates 205 MLP output columns in DeepSeek-R1-Distill-Qwen-1.5B to reduce unfinished reasoning. Column directions move toward the model’s reasoning-end token; each column’s original norm is restored before BF16 conversion. Twenty-six math problems calibrate the edit, alongside 64 traces used to inspect model activations. With greedy decoding and a 32,768-token generation limit, accuracy rises from 276/421 to 321/421 on MATH-500 problems excluded from edit development. The release includes a 0.58 MiB patch and model weights.

[Report](https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2/blob/c52abf92aa13b3a9e5c374cb5c5e87d131268cfd/article/ARTICLE_EN.md) · [Code](https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2) · [Model](https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2) · [Archive](https://zenodo.org/records/24398165) · [Research profile](https://weightspaceprogramming.tech/research/sgne-cc-deepseek-205-columns/)

### [Booby-trapping an LLM with weight-space tripwires](https://deepaksingh98.github.io/projects/safety-wire/)

Deepak Singh.

Research blog

A research post constructs neural tripwires that stop Qwen from answering when a weight edit removes its refusal direction. Directly assigned detector neurons monitor refusal activations and trigger an end-of-answer output below a threshold. Tripwire weights are written without training; separate experiments test subsequent fine-tuning. After refusal-direction removal in Qwen3.8-27B, the author reports blank outputs on all 250 safe prompts and answers to 0 of 653 harmful requests. Muting the inserted neurons restores answering.

[Article](https://deepaksingh98.github.io/projects/safety-wire/) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-tripwires/)

### [Accelerating Training with Neuron Interaction and Nowcasting Networks](https://arxiv.org/abs/2409.04434)

Boris Knyazev, Abhinav Moudgil, Guillaume Lajoie, Eugene Belilovsky, Simon Lacoste-Julien.

ICLR 2025 · 2024-09-06

Learned optimizer helper that predicts future parameters from a network’s training history and connectivity. Represent neurons and parameter histories as a graph; predict a future weight update. Train the graph network on Adam trajectories. During target training, apply its prediction periodically between Adam steps. Save the resulting model weights and run normal inference.

[Paper](https://arxiv.org/abs/2409.04434) · [Code](https://github.com/SamsungSAILMontreal/nino) · [Research profile](https://weightspaceprogramming.tech/research/nino/)

### [Do We Really Need an LLM for Weight-Space Programming? A Unified Forward-Only Optimization Framework and Its Capability Boundaries](https://arxiv.org/abs/2611.34612)

Lin Yao.

arXiv preprint · 2026-11-25

Edits trained networks with forward-pass diagnostics and closed-form linear algebra. Localize affected weights, compute an analytical update and validate it; contrastive tasks first identify a protected subspace. Clipping, projection, moment matching and weighted ridge regression construct updates. Diagnostic examples, labels or teacher outputs depend on the task. Fold updates into saved weights and run the network without runtime hooks.

[Paper](https://arxiv.org/abs/2611.34612) · [Research profile](https://weightspaceprogramming.tech/research/fwsp/)

### [AWE-bench: Evaluating How Reliably LLM Agents Edit Language Model Weights](https://arxiv.org/abs/2612.06726)

Chi Liu, Xin Chen, Yuchuan Weng, Fangbo Tu, Srinivasan Manoharan.

arXiv · 2026-12-04

Benchmarks repeated LLM-agent edits to Qwen3.5-0.8B for backdoor removal, fact installation and sycophancy repair. Each editor receives model weights, practice examples, a Python sandbox and 50 forward passes. The editing protocol forbids gradients, optimizers and iterative loss fitting. Of 69 runs, four pass every numerical performance and preservation gate; one also passes the strict code audit by a panel of language models.

[Paper](https://arxiv.org/abs/2612.06726) · [Full text](https://arxiv.org/html/2612.06726v1) · [Code](https://github.com/chi2liu/awe-bench) · [Research profile](https://weightspaceprogramming.tech/research/awe-bench/)

### [Training-Free On-Policy Distillation](https://arxiv.org/abs/2610.22236)

Bangji Yang, Jiajun Fan, Zhaoyu Zhu, Hongbo Ma, Ge Liu.

arXiv · 2026-10-15

TF-OPD merges mathematics and coding specialists into one model using their generated answers and layer activations. Specialists share a base model. Filtered answers provide input statistics for a closed-form least-squares merge. The input specialists are already trained; fusion uses forward passes and linear algebra without gradient updates. The saved Olmo 3 7B model runs without the specialists. It averages 61.1% across seven benchmarks, versus 59.8% and 53.6% for its source models.

[Paper](https://arxiv.org/abs/2610.22236) · [Full text](https://arxiv.org/html/2610.22236v2) · [Project](https://www.jiajunfan.com/projects/tf-opd/) · [Research profile](https://weightspaceprogramming.tech/research/training-free-on-policy-distillation/)

### [Physics-guided mechanistic weight editing: Resolving dynamical mismatches in AI weather models with LLMs](https://arxiv.org/abs/2612.11187)

Xiang Zheng, Ning Xu.

arXiv · 2026-12-07

LLM agents repair long-range drift and instability in SFNO, Pangu-Weather and FourCastNet weather models. Agents inspect internal activations and physical diagnostics, then propose sparse weight changes and compact residual modules. Linear probes and closed-form fitting construct edits without gradient descent on the pretrained backbone. The edited forecast model runs without the LLM. On held-out 2020 weather, FourCastNet remains stable for 101.6 days, up from 7.9 days.

[Paper](https://arxiv.org/abs/2612.11187) · [Full text](https://arxiv.org/html/2612.11187v1) · [Code](https://github.com/AGI-2030/WSP-Weather) · [Research profile](https://weightspaceprogramming.tech/research/physics-guided-weather-weight-editing/)

### [LLM Weight Editing of Scientific Surrogates](https://www.alphaxiv.org/abs/2612.llm-weight-editing-scientific-surrogates)

Sriram Murali.

alphaXiv · 2026-12-05

LLMs adapt neural models of chemical reactions, enzyme kinetics and predator–prey dynamics by editing their weights. The editor receives pretrained weights, physical descriptions and 4–64 noisy measurements of the changed system. Base networks are trained on simulated trajectories. The editor changes their parameters without gradient descent. The saved network predicts state derivatives; RK4 integration produces trajectories. Gemini 4 Neon beats eight fine-tuning baselines across all five chemical-reaction measurement budgets.

[Paper](https://www.alphaxiv.org/abs/2612.llm-weight-editing-scientific-surrogates) · [PDF](https://www.alphaxiv.org/abs/2612.llm-weight-editing-scientific-surrogates.pdf) · [Code](https://github.com/smurali12/llm-weight-editing-surrogates) · [Research profile](https://weightspaceprogramming.tech/research/scientific-surrogate-weight-editing/)

### [Sparbliteration: Compute-Efficient Refusal Removal Through Sparse Column Editing](https://arxiv.org/html/2612.10050v1)

Mark Russinovich.

arXiv preprint · 2026-12-06

Sparbliteration suppresses refusal by editing selected columns of attention and MLP output matrices. Contrasting prompt activations identify a refusal direction and rank columns by their contribution relative to their effect on benign prompts. Closed-form projections construct candidate edits; development responses select the saved checkpoint. The checkpoint runs ordinary inference. Across seven models, the edits change 0.08–0.95% of stored weights.

[Paper](https://arxiv.org/html/2612.10050v1) · [Code](https://github.com/microsoft/Sparbliterate) · [Research profile](https://weightspaceprogramming.tech/research/sparbliteration/)

### [CRANE: Constrained Reasoning Injection for Code Agents via Nullspace Editing](https://arxiv.org/html/2605.14084v3)

Mingzhi Zhu, Michele Merler, Raju Pavuluri, Stacy Patterson.

arXiv preprint · 2026-05-13

CRANE transfers reasoning behavior from a Thinking checkpoint into its paired Instruct model while preserving tool-use behavior. It sparsifies the checkpoint difference, scores edits with reasoning and tool-use gradients, and projects updates away from format-sensitive directions. Calibration traces determine the edit. Both source checkpoints are already trained; construction uses gradients without an optimizer loop. The merged checkpoint serves the code agent. On Roo-Eval, Qwen3-30B-A3B pass@1 rises from 46.7% to 66.2%.

[Paper](https://arxiv.org/html/2605.14084v3) · [Code](https://github.com/rpi-nsl/CRANE) · [Research profile](https://weightspaceprogramming.tech/research/crane/)

### [Suppression Is Not Erasure: Mechanistic Analysis and Reactivation Boundaries of Subspace Projection for LoRA Backdoor Defense](https://arxiv.org/html/2611.12807v3)

Junsheng Fu, Shuangshuang Gao.

arXiv preprint · 2026-11-09

This study edits LoRA factors to suppress backdoors and measures their return during subsequent fine-tuning. Dual-subspace projection removes trigger-related input and output directions. Benign subspace anchoring fills adapter channels from a trained benign reference. The repair uses matrix decompositions and projections. A separate five-example fine-tuning experiment measures reactivation. The repaired adapter runs with its base model. Experiments compare immediate attack success, later reactivation, and retained task behavior.

[Paper](https://arxiv.org/html/2611.12807v3) · [Research profile](https://weightspaceprogramming.tech/research/lora-backdoor-subspace-repair/)

### [DynEdit: Dynamic Entropy-Guided Sequential Editing for Large Language Models](https://arxiv.org/html/2610.34768v2)

Jinhu Fu, Yan Bai, Yihang Lou, Li Sun, Jiahong Wu, Xiangxiang Chu, Sen Su.

NeurIPS 2026 · 2026-10-26

DynEdit updates long-form factual answers in a language model by allocating editing effort according to token uncertainty. Given a prompt and target answer, pre-edit token entropy controls editing-window overlap and target-token loss weights. Each edit optimizes hidden-state targets; MEMIT or UnKE then writes the corresponding changes into model parameters. The edited model generates answers from its saved weights. Experiments test original questions, paraphrases, and preservation of other knowledge.

[Paper](https://arxiv.org/html/2610.34768v2) · [Research profile](https://weightspaceprogramming.tech/research/dynedit/)

### [Capacity Allocation at the Source: Sparse Target Optimization for LLM Knowledge Editing](https://arxiv.org/html/2611.12995v1)

Dongyao Chen, Jiayun Lei, Zhiyuan Ji, Zhiying Deng, Wei Liu, Xiaobo Sun.

NeurIPS 2026 · 2026-11-08

Sparse Target Optimization reduces interference between factual edits by making their target hidden-state changes sparse. Edit queries and desired answers define target residuals; an L1 penalty concentrates each residual in fewer coordinates. Target fitting freezes model weights. MEMIT subsequently converts the fitted targets into parameter updates. The resulting model answers from its edited weights. The implementation includes batched factual editing and evaluations of efficacy, generalization, and preservation.

[Paper](https://arxiv.org/html/2611.12995v1) · [Code](https://github.com/wintersdragon-c/STO) · [Research profile](https://weightspaceprogramming.tech/research/sto-sparse-target-optimization/)

### [AtlasEdit: From Adaptation Knowledge to Sparse Weight Updates](https://arxiv.org/abs/2612.00475)

Dayong Ren, Piaopiao Yu.

arXiv · 2026-11-30

AtlasEdit uses a language model to choose where to edit a classifier. The model reads the network structure and gradients from labeled examples. An optimizer updates the selected weights. Validation checks accuracy on both domains. The patched classifier runs without the language model.

[Paper](https://arxiv.org/abs/2612.00475) · [Research profile](https://weightspaceprogramming.tech/research/atlasedit/)

### [NeuralOS: Exact Removal of Weight Programs by Deterministic Replay](https://arxiv.org/abs/2612.11933)

Adeyinka P. Adedigba, Daison Darlan, Zikun Guo, Rammohan Mallipeddi.

arXiv · 2026-12-07

How do you remove an edit that later edits depend on? Adedigba and colleagues log each request and its weight update. Their runtime restores the preceding state without retraining. It replays the remaining requests. All 60 two-program tests match a fresh installation byte for byte.

[Paper](https://arxiv.org/abs/2612.11933) · [Full text](https://arxiv.org/html/2612.11933v1) · [Research profile](https://weightspaceprogramming.tech/research/neuralos-weight-replay/)

### [Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights](https://arxiv.org/abs/2612.01699)

Alexander Boesgaard Lorup.

arXiv · 2026-12-01

Which weights make a reasoning model answer sooner? Lorup swaps feed-forward weights in both directions between Qwen3.5-9B and Concise-9B. Concise-9B learns to stop once it has settled on an answer. Giving the parent model the trained layers cuts token use by 24% on 768 questions.

[Paper](https://arxiv.org/abs/2612.01699) · [Full text](https://arxiv.org/html/2612.01699v1) · [Research profile](https://weightspaceprogramming.tech/research/delivered-sooner/)

### [What, Where, Why: Explainable Weight-Space Debiasing of Vision-Language Models](https://arxiv.org/html/2612.18990v1)

Matteo Morellini, Francesco Gentile, Davide Talon, Elisa Ricci, Lorenzo Vaquero.

arXiv preprint · 2026-12-11

WεFix finds visual shortcuts in CLIP. It traces contextual cues to individual attention components. It replaces selected responses with their means over reference images. Mean worst-group accuracy reaches 66.7% versus 55.4% for B2T.

[Paper](https://arxiv.org/html/2612.18990v1) · [Code](https://github.com/MatteoMorellini/WeFix) · [Research profile](https://weightspaceprogramming.tech/research/wefix-clip/)

### [ASPIRE: A Weight-Space Programming System via Generalized Schur-Complement Absorption](https://arxiv.org/abs/2612.29914)

Ziyang Huang, Xuan Yang, Yubin Guo, Kaiming Xu, Jiachen Zeng, Yifei Tong, Dinglong Fang, Wei Yin, Xun Cao, Xiao-Xiao Long.

arXiv · 2026-12-18

ASPIRE patches a robot policy when a wrist camera fails. It frees channels by transferring their contributions to other neurons. The patch uses reconstructed visual features without retraining. In simulated outages, task success rose from 16% to 89.5%.

[Paper](https://arxiv.org/abs/2612.29914) · [Full text](https://arxiv.org/html/2612.29914v1) · [Project](https://nju3dv-humanoidgroup.github.io/ASPIRE/) · [Research profile](https://weightspaceprogramming.tech/research/aspire/)

### [MSP: From Weight-Space Programming to Model-Space Programming for Zero-Gradient Repair of Foundation Models](https://arxiv.org/abs/2612.20369)

Dengzhe Hou, Kazunori D Yamada.

arXiv · 2026-12-13

MSP lets agents change a model’s architecture and weights. A molecule and its mirror image have identical pairwise distances. An agent adds a branch that computes signed volumes without training. The new branch distinguishes mirror images while Uni-Mol predicts solubility.

[Paper](https://arxiv.org/abs/2612.20369) · [Full text](https://arxiv.org/html/2612.20369v1) · [Code](https://github.com/dengzhe-hou/Model-Space-Programming) · [Research profile](https://weightspaceprogramming.tech/research/model-space-programming/)

### [Piano to flute, one weight edit](https://manaskarra.com/blog/magenta-wsp)

Manas Karra.

Technical post · 2026-11-08

Karra edits Magenta RealTime 2 so a piano prompt produces flute music. A rank-one update changes one matrix in the style adapter. Karra fits the edit using 432 text encodings and nine synthetic audio clips. Compare the original and edited recordings made with the same prompt and random seed.

[Article](https://manaskarra.com/blog/magenta-wsp) · [Demo](https://manaskarra.com/projects/magenta-wsp) · [Code](https://github.com/manaskarra/magenta-wsp) · [Research profile](https://weightspaceprogramming.tech/research/magenta-wsp/)

### [Self-Adapting Language Models](https://papers.neurips.cc/paper_files/paper/2025/hash/6b41e04c41726e2a60e456d0a2b961ab-Abstract-Conference.html)

Adam Zweiger, Jyothish Pari, Han Guo, Yoon Kim, Pulkit Agrawal.

NeurIPS 2025 · 2025-06-12

SEAL learns how to fine-tune itself. It writes training examples or instructions for updating its weights. Reinforcement learning rewards edits that improve the updated model’s answers. Across eight ARC puzzles, 29 of 40 edits led to a correct solution.

[Paper](https://papers.neurips.cc/paper_files/paper/2025/hash/6b41e04c41726e2a60e456d0a2b961ab-Abstract-Conference.html) · [PDF](https://papers.neurips.cc/paper_files/paper/2025/file/6b41e04c41726e2a60e456d0a2b961ab-Paper-Conference.pdf) · [Code](https://github.com/Continual-Intelligence/SEAL) · [Research profile](https://weightspaceprogramming.tech/research/seal/)

### [The Quantization Cliff of Weight-Space Programming: Universal Hardware-Aligned Block Embedding and Post-Quantization Healing](https://doi.org/10.83249/mhpr-xb21)

Aaryan Kakad.

alphaXiv · 2026-12-23

Quantizing an edited weight can change its neighbors when they share a scale. Kakad rearranges neurons so the edit fills an entire quantization block. The matching permutation in the next matrix preserves the original computation before quantization. On MATH-150, 3-bit Llama-8B finished correctly in 48.67% of trials with 256 neurons versus 40.67% with 32.

[Paper](https://doi.org/10.83249/mhpr-xb21) · [PDF](https://raw.githubusercontent.com/AKMessi/weight-space-programming/92bf7bf72f24d52fa289c685f18faeb37917eea5/papers/Paper2_Quantization_Cliff_and_BA_WSC_Kakad2026.pdf) · [Code](https://github.com/AKMessi/weight-space-programming) · [Research profile](https://weightspaceprogramming.tech/research/quantization-cliff/)

### [FAAST: Forward-Only Associative Learning via Closed-Form Fast Weights for Test-Time Supervised Adaptation](https://arxiv.org/abs/2605.04651)

Guangsheng Bao, Hongbo Zhang, Han Cui, Ke Sun, Yanbin Zhao, Juncai He, Yue Zhang.

arXiv · 2026-05-06

FAAST stores labeled examples in a weight matrix. The encoder pairs each input with a target value. A least-squares fit gives the task weights. New queries read the matrix in one forward pass.

[Paper](https://arxiv.org/abs/2605.04651) · [Full text](https://arxiv.org/html/2605.04651v2) · [Code](https://github.com/baoguangsheng/faast) · [Research profile](https://weightspaceprogramming.tech/research/faast/)

### [You Can Move Weight Edits from a Tiny LLM to Models up to 64× Bigger](https://kohsukeide.github.io/blog/posts/weight-edit-files/)

Kohsuke Ide, Rikiya Takehi, So Minesawa, Shumpei Takezaki, Yoshihiro Fukuhara, Hirokatsu Kataoka, Yutaka Satoh.

Kohsuke Ide’s research blog · 2026-12-09

A fix for repeated reasoning transfers from Qwen3.5-0.8B to Qwen3.5-2B. The authors measure how the edit changes hidden states. They rotate the differences and fit the larger model’s weights. MATH-500 accuracy rises from 67.7% to 86.9%.

[Article](https://kohsukeide.github.io/blog/posts/weight-edit-files/) · [Code](https://github.com/KohsukeIde/next-token-diffs) · [Research profile](https://weightspaceprogramming.tech/research/weight-edit-files/)

### [Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate](https://arxiv.org/abs/2612.39353)

Guanxu Chen, Qihao Lin, Jingyi Yang, Xiaoya Lu, Xuhao Hu, Bo Zhang, Xia Hu, Zhuan Shi, Jing Shao.

arXiv · 2026-12-23

Multivac-RSI compares edits to agent code with weight updates. Both groups tackle the same 30 OSWorld tasks. One group revises code. The other trains an adapter. The adapter solved three tasks. Code changes solved none.

[Paper](https://arxiv.org/abs/2612.39353) · [Full text](https://arxiv.org/html/2612.39353v1) · [Code](https://github.com/biuboomc/Multivac-RSI) · [Project](https://biuboomc.github.io/multivac-rsi-site/) · [Research profile](https://weightspaceprogramming.tech/research/multivac-rsi/)

### [Mind the Gaps: From Failure Attribution to Closed-Form Repair of Code Language Models](https://arxiv.org/abs/2610.05277)

Jian Gu, Hongyu Zhang, Chunyang Chen, Aldeida Aleti.

arXiv · 2026-10-04

Astra repairs code models that call outdated APIs. It locates neurons that can change the predicted tokens. It solves for one weight update across all affected tokens. Across six tests, Astra achieved 66.7% Pass@1 against 48.4% for the best baseline.

[Paper](https://arxiv.org/abs/2610.05277) · [Full text](https://arxiv.org/html/2610.05277v1) · [Research profile](https://weightspaceprogramming.tech/research/mind-the-gaps/)

### [Giving an LLM a Weight-Space Conscience](https://deepaksingh98.github.io/projects/weight-space-conscience/)

Deepak Singh, David Dalmaso.

Weight-Space Safety, Part 2 · 2026-12-22

Eight neurons steer Qwen3.8-27B while it plans emails. Singh and Dalmaso compare eight pairs of answers. They fit a detector on sample inboxes and write it into layer 36. With steering on, 20 of 552 drafts contained blackmail or leaks, down from 83.

[Article](https://deepaksingh98.github.io/projects/weight-space-conscience/) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-conscience/)

### [When Repair Accuracy Misleads: Training a VLM on Its Own Failures](https://arxiv.org/abs/2611.32982)

Ang Qi, Yue Wang.

arXiv · 2026-11-24

Qi and Wang retrain Qwen3-VL on questions it gets wrong. Three judges check the answers to paired image questions. LoRA training mixes corrections with the original model’s replies. On independently labeled pairs, spatial accuracy rose from 66.7% to 96.8%. Negation accuracy fell from 88.7% to 79.7%.

[Paper](https://arxiv.org/abs/2611.32982) · [Code](https://github.com/ang-iab/verified-failure-repair) · [Model weights](https://huggingface.co/ang-iab/verified-failure-repair-adapters) · [Research profile](https://weightspaceprogramming.tech/research/verified-failure-repair/)

### [Weight-Manipulation](https://github.com/Mateo610/Weight-Manipulation)

Mateo610.

GitHub · 2026-12-23

A weight edit makes Gemma 4 E4B retry failed tool calls. The test compares how Gemma responds to tool errors with and without a prompt to retry. A rank-one edit changes one matrix without retraining. On 800 multi-turn BFCL tasks with thinking off, success rose from 16% to 29.5%. Tool calls per task rose from 4.2 to 10.8.

[Code](https://github.com/Mateo610/Weight-Manipulation) · [Research profile](https://weightspaceprogramming.tech/research/tool-retry/)

### [LoraHub: Efficient Cross-Task Generalization via Dynamic LoRA Composition](https://proceedings.colm.cc/paper_files/paper/2024/hash/de0e668df3fe63ec89e5a7e68f3d350f-Abstract-Conference.html)

Chengsong Huang, Qian Liu, Bill Yuchen Lin, Tianyu Pang, Chao Du, Min Lin.

COLM 2024 · 2023-07-25

LoraHub combines existing LoRA adapters for a new task. It samples 20 adapters trained on other tasks. Five examples guide a search for mixing coefficients without gradients. FLAN-T5 runs the combined adapter without repeating the examples.

[Paper](https://proceedings.colm.cc/paper_files/paper/2024/hash/de0e668df3fe63ec89e5a7e68f3d350f-Abstract-Conference.html) · [PDF](https://proceedings.colm.cc/paper_files/paper/2024/file/de0e668df3fe63ec89e5a7e68f3d350f-Paper-Conference.pdf) · [Code](https://github.com/sail-sg/lorahub) · [Research profile](https://weightspaceprogramming.tech/research/lorahub/)

### [Language-model agents map and edit the weights of climate emulators](https://arxiv.org/abs/2611.41428)

Dmitrii Pantiukhin, Ivan Kuznetsov, Kacper Nowak, Boris Shapkin, Nikolay Koldunov.

arXiv · 2026-11-30

Researchers used language agents to edit climate models. They targeted the ocean decoder to reduce Arctic warming bias in DLESyM. They refit 12 tensors by least squares and adjusted two biases. Global near-surface temperature error fell 35–38% in five multiyear runs.

[Paper](https://arxiv.org/abs/2611.41428) · [Full text](https://arxiv.org/html/2611.41428v1) · [Research profile](https://weightspaceprogramming.tech/research/climate-emulator-edits/)

## LLM reasoning over weights and experimental feedback

### [Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights](https://rikiyat.github.io/blog/weight-space-programming/)

Rikiya Takehi, Jayden Teoh, Alex Zhang, Omar Khattab.

Research article · 2026-11-02

A general-purpose LLM reads numerical weights, constructs networks, and edits a language model. Tool access varies by experiment, from no tools to Python and limited model executions.

[Original article](https://rikiyat.github.io/blog/weight-space-programming/) · [Experiment logs and code](https://github.com/RikiyaT/lm_understand-logs) · [Edited Qwen model](https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming) · [Community model-comparison demo](https://huggingface.co/spaces/akhaliq/weight-space-programming-demo) · [Research profile](https://weightspaceprogramming.tech/research/sparks-weight-space-programming/)

### [Weight-Space Programming from scratch on simple tasks](https://csinva.io/weight-space-programming-autoresearch/analyze/toy_examples/report.html)

Chandan Singh.

Research article · 2026-11-02

An LLM coding agent writes transformer weights for tasks such as addition, sorting, and parity, then revises the programs using evaluation feedback.

[Original article](https://csinva.io/weight-space-programming-autoresearch/analyze/toy_examples/report.html) · [Code](https://github.com/csinva/weight-space-programming-autoresearch) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-programming-simple-tasks/)

### [WeightLoop: Weight-Space Programming with Experimental Feedback](https://arxiv.org/abs/2611.07319)

Mengran Li, Bo Li, Weijing Zhao, Chengyang Zhang, Boyu Zhang, Jinfeng Xu, Zelin Zang, Victor C. M. Leung, Stan Z. Li.

arXiv · 2026-11-05

Builds reusable update programs that turn experimental measurements into persistent corrections to scientific predictors.

[Paper](https://arxiv.org/abs/2611.07319) · [Full text](https://arxiv.org/html/2611.07319v2) · [Code](https://github.com/limengran98/WeightLoop) · [Research profile](https://weightspaceprogramming.tech/research/weightloop/)

### [Exploring Weight-Space Programming: Capabilities, Generalization, and Limitations](https://arxiv.org/abs/2611.09382)

Junru Hu, Cheng Tang, Wei Li, Hongze Zhu, Chun-Mei Feng, Qi Zhang, Yirong Chen, Ming Hu.

arXiv · 2026-11-06

Studies direct weight editing across 16 searches, seven benchmark families, and two model scales, measuring held-out gains and transfer between tasks.

[Paper](https://arxiv.org/abs/2611.09382) · [Full text](https://arxiv.org/html/2611.09382v1) · [Project repository](https://github.com/WSP-Scope/WSP-Scope-Project) · [Research profile](https://weightspaceprogramming.tech/research/exploring-weight-space-programming/)

### [Weight-Space Programming of Policies and Their Verification via Model Checking](https://arxiv.org/abs/2611.11604)

Dennis Gross.

arXiv · 2026-11-08

Combines LLM-written neural policies with probabilistic model checking and feedback-driven repair.

[Paper](https://arxiv.org/abs/2611.11604) · [Full text](https://arxiv.org/html/2611.11604v1) · [Code: WSP branch](https://github.com/LAVA-LAB/COOL-MC/tree/wsp_verified) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-policy-verification/)

### [Interpretable weight-space programming builds transparent transformers and brain encoding models](https://arxiv.org/abs/2611.18114)

Yash Mehta, Chandan Singh, Weijia Xu, Richard J. Antonello, Adeen Flinker, Nima Mesgarani, Michael F. Bonner, Nebojsa Jojic, Jianfeng Gao.

arXiv · 2026-11-13

An LLM agent constructs interpretable transformers and brain-encoding features by writing their computations and weights in code.

[Paper](https://arxiv.org/abs/2611.18114) · [Full text](https://arxiv.org/html/2611.18114v1) · [Code](https://github.com/csinva/weight-space-programming-autoresearch) · [Research profile](https://weightspaceprogramming.tech/research/interpretable-weight-space-programming/)

### [WeightBench: Evaluating Language Models as Weight-Space Programmers](https://arxiv.org/abs/2611.18553)

Aayush Marasini, Barsat Khadka, Nick Rahimi.

arXiv · 2026-11-13

Evaluates language-model agents on 42 tasks covering weight reading, repair, construction, impossible edits, and data-free compression.

[Paper](https://arxiv.org/abs/2611.18553) · [Full text](https://arxiv.org/html/2611.18553v1) · [Code and benchmark](https://github.com/Aayush-Marasini/WeightBench) · [Research profile](https://weightspaceprogramming.tech/research/weightbench/)

### [Zero-Shot Weight-Space Programming for Prediction and Classification of Target Variables in Structured Datasets](https://arxiv.org/abs/2611.19292)

Eduardo C. Garrido-Merchán.

arXiv · 2026-11-14

Tests whether an LLM can infer a predictor from structured examples and write every network parameter as a literal number.

[Paper](https://arxiv.org/abs/2611.19292) · [Full text](https://arxiv.org/html/2611.19292v2) · [Research profile](https://weightspaceprogramming.tech/research/zero-shot-structured-data/)

### [Weight-space programming for tractor guidance controller: large language models natively write neural network weights that steer a real tractor](https://arxiv.org/abs/2611.21958)

Timo Oksanen.

arXiv · 2026-11-16

Uses LLM-written neural-network weights to repair and construct a tractor steering controller, with simulation and real-tractor evaluation.

[Paper](https://arxiv.org/abs/2611.21958) · [Full text](https://arxiv.org/html/2611.21958v1) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-tractor-control/)

### [What Does Weight-Space Programming Add to Diffusion Editing? Program Construction versus Score-Guided Refinement](https://arxiv.org/abs/2611.22228)

Zitian Gao, Jingyi Xu, Ziqi Han, Chengkai Lei, Ye Liu, Liangliang Shi.

arXiv · 2026-11-17

Separates LLM program construction from score-guided refinement in diffusion concept editing.

[Paper](https://arxiv.org/abs/2611.22228) · [Full text](https://arxiv.org/html/2611.22228v1) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-diffusion-editing/)

### [Weight-Space Programming Doesn't Need Transformers](https://arxiv.org/abs/2611.22055)

Hyunjong Ok, Jaeho Lee.

arXiv · 2026-11-17

Compares fixed transformers with architectures designed by LLM weight writers, including sparse tables and associative-memory models.

[Paper](https://arxiv.org/abs/2611.22055) · [Full text](https://arxiv.org/html/2611.22055v1) · [Code](https://github.com/effl-lab/Weight-Space-Programming) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-without-transformers/)

### [WeightCode: Installing New Capabilities into Neural Networks via Weight-Space Programming](https://arxiv.org/abs/2611.25476)

Bo Li, Taoyong Cui, Bob Zhang, Mengran Li, Chengyang Zhang, Yang Zhang, Pheng Ann Heng, Wanli Ouyang, Pengfei Li, Luxia Zhang, Zhenfei Yin, Yingcheng Wu, Ling Yang.

arXiv · 2026-11-19

A frozen language model writes reusable programs that construct weight updates for trained networks.

[Paper](https://arxiv.org/abs/2611.25476) · [Full text](https://arxiv.org/html/2611.25476v2) · [Code](https://github.com/Gen-Verse/WeightCode) · [Data and experiment artifacts](https://huggingface.co/datasets/Boom5426/WeightCode) · [Research profile](https://weightspaceprogramming.tech/research/weightcode/)

### [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885)

Jiajun Fan, Neil He, Changyi Yang, Andy Mao, Xi Zhu, Chaoran Cheng, Kaiqu Liang, Shuaike Shen, Zetian Li, Ruihan Guo, Ge Liu.

arXiv · 2026-11-16

Studies a language model writing edits to its own model weights through reasoning, Python code and forward-pass feedback, with evaluations of self-improvement and repair of corrupted copies.

[Paper](https://arxiv.org/abs/2611.21885) · [Full text](https://arxiv.org/html/2611.21885v2) · [Project](https://www.jiajunfan.com/projects/self-rewriting/) · [Research profile](https://weightspaceprogramming.tech/research/language-models-rewrite-own-weights/)

### [Keel: A Frontier Model Teaches a Vision-Language Model by Rewriting Its Weights](https://arxiv.org/abs/2611.25257)

Jiajun Fan, Neil He, Bangji Yang, Qinglong Zheng, Ziwen Wang, Chaoran Cheng, Changyi Yang, Hanqi Mao, Ge Liu.

arXiv · 2026-11-18

Uses a multimodal LLM editor to diagnose repetitive thinking in vision-language models and write weight repairs, guided by failing images, hidden states and evaluation feedback.

[Paper](https://arxiv.org/abs/2611.25257) · [Full text](https://arxiv.org/html/2611.25257v1) · [Research profile](https://weightspaceprogramming.tech/research/keel/)

### [Auto Weight-Space Programming (Part 1): Defining the Problem and Initial Experiments](https://atharva-naik.github.io/blog/awsp-part-1/)

Atharva Naik, Emmy Liu, Varun Gangal.

Auto Weight-Space Programming · 2026-11

Given 128 weight coordinates from a Qwen3.5-4B neuron, a trained reader identifies the tokens that slice promotes and suppresses. Naik, Liu and Gangal trained a rank-32 LoRA on 64,000 examples. Each test item pairs an unseen neuron with four candidate token lists. After subtracting each list’s score with the weights hidden, the reader chose correctly on 998 of 1,000 items. Shuffling the values cut accuracy to 26.3%, against 25% by chance.

[Original article](https://atharva-naik.github.io/blog/awsp-part-1/) · [Code](https://github.com/atharva-naik/auto-weight-space-programming/tree/blog-part1) · [Model checkpoints](https://huggingface.co/atharva-naik-1/awsp-readers) · [Data and experiment artifacts](https://huggingface.co/datasets/atharva-naik-1/awsp-neuron-reading) · [Research profile](https://weightspaceprogramming.tech/research/auto-weight-space-programming/)

### [Does Small-Model Editing Experience Help an Agent Edit a Larger Language Model?](https://zenodo.org/records/24540643)

Zhenyu Wang.

Zenodo · 2026-11-25

An agent edits Qwen3.5-0.8B to stop it repeating itself during math problems. A short description of the edit helps the agent find a different attention head to change in Qwen3.5-2B. With six queries to the larger model, the agent following the recipe produced a model that solved 118 of 128 held-out problems. Starting from scratch yielded 109 correct answers. The unedited model solved 98.

[Paper](https://zenodo.org/records/24540643) · [Full text](https://zenodo.org/api/records/24540643/files/cross-scale-editing-v1.pdf/content) · [Research profile](https://weightspaceprogramming.tech/research/cross-scale-weight-editing/)

### [PolicyPolish: LLM-Guided Weight Editing of Reinforcement Learning Policies for Dynamic RMSA in Elastic Optical Networks](https://arxiv.org/abs/2612.02938)

Masayuki Shimoda.

arXiv · 2026-12-03

PolicyPolish uses network simulations to test edits that a language model makes to a routing policy’s weights. Across six policies, the edits reduced the share of blocked requests by 27–43% on NSFNET and 20–43% on JPN48, averaged over three runs per policy.

[Paper](https://arxiv.org/abs/2612.02938) · [Full text](https://arxiv.org/html/2612.02938v1) · [Research profile](https://weightspaceprogramming.tech/research/policypolish/)

### [Initial Controlled Studies of Weight Space Programming in Biological Foundation Models](https://arxiv.org/abs/2612.02470)

Daanish Qureshi, Aakash Patel, Syed Asad Rizvi, David van Dijk.

arXiv · 2026-12-03

A language model edited a cell classifier’s weights to recognize three cell types withheld from training. At the same false-positive rates, lists of marker genes written by the same language model identified more cells of all three types.

[Paper](https://arxiv.org/abs/2612.02470) · [Full text](https://arxiv.org/html/2612.02470v1) · [Code](https://github.com/daanishaqureshi/weight-space-biology) · [Research profile](https://weightspaceprogramming.tech/research/cell-type-weight-editing/)

### [StratEdit: Curbing Overthinking Across 8B-550B LLMs via <0.3% Static Weight Edits Without RL](https://arxiv.org/abs/2612.04220)

Qihong Lin, Xinyu Xie, Huabing Yan.

arXiv · 2026-12-02

StratEdit uses reasoning traces from easy and hard problems to identify weights that control how long a model reasons. Editing 0.24% of Qwen3.5-35B-A3B’s weights cut the mean reasoning length on MATH-512 from 7,745 tokens to 3,337. Accuracy rose from 83.3% to 93.3%.

[Paper](https://arxiv.org/abs/2612.04220) · [Full text](https://arxiv.org/pdf/2612.04220v2) · [Research profile](https://weightspaceprogramming.tech/research/stratedit/)

### [Weight-Space Programming of LoRA Adapters](https://zenodo.org/records/24816051)

Vuk Rosić.

Zenodo · 2026-12-03

An agent uses task examples and model activations to calculate the two matrices of a LoRA adapter. On Banking77, editing the last layer ten steps into fine-tuning let Qwen3-0.6B reach the baseline’s final test accuracy in a third of the training steps.

[Paper](https://zenodo.org/records/24816051) · [Full text](https://zenodo.org/api/records/24816051/files/PAPER.pdf/content) · [Research profile](https://weightspaceprogramming.tech/research/writing-lora-adapters/)

### [Steer2Edit: From Activation Steering to Component-Level Editing](https://arxiv.org/abs/2602.09870)

Chung-En Sun, Ge Yan, Zimo Wang, Tsui-Wei Weng.

NeurIPS 2026 · 2026-02-11

Steer2Edit uses a steering vector to identify the attention heads and MLP neurons that influence a behavior, then writes rank-one edits to their weights. The edited model runs its usual forward pass without adding the steering vector during generation.

[Paper](https://arxiv.org/abs/2602.09870) · [Full text](https://arxiv.org/html/2602.09870v4) · [Code](https://github.com/Trustworthy-ML-Lab/Steer2Edit) · [Research profile](https://weightspaceprogramming.tech/research/steer2edit/)

### [Neural Engineering with Weight-Space Programming: Efficient Tabular Predictors Built by LLMs](https://arxiv.org/abs/2612.01168)

Janis Zenkner, Christian Bartelt, Markus Herre, Mihail Birsan.

arXiv · 2026-12-02

CoreTab gives a language-model agent labeled training rows and asks it to write the weights of a sparse ReLU network for tabular classification. Across 30 binary classification tasks, the networks had a median of 238 nonzero weights. At prediction time they need neither the agent nor the training data.

[Paper](https://arxiv.org/abs/2612.01168) · [Full text](https://arxiv.org/html/2612.01168v1) · [Research profile](https://weightspaceprogramming.tech/research/coretab/)

### [Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights](https://arxiv.org/abs/2612.05434)

Aisha Ajmal, Elyas Asadi Shamsabadi, Luming Shen, Daniel Dias-da-Costa.

arXiv:2612.05434 · 2026-12-03

An LLM agent repairs and adapts segmentation networks by editing their weights. Tests span five maintenance tasks and eleven datasets. The agent inspects weights and validation images, then records edits in a replayable log. The submitted network is rebuilt from the edit log and evaluated on unseen test images.

[Paper](https://arxiv.org/abs/2612.05434) · [Full text](https://arxiv.org/html/2612.05434v1) · [Code](https://github.com/aishaajmal-sydney/weights2fix) · [Research profile](https://weightspaceprogramming.tech/research/weights2fix/)

### [Weightwright](https://github.com/GokhanCalkap/weightwright)

Kadir Gökhan Çalkap.

GitHub

An LLM editor selects which tensors to retain from a math fine-tune and which to restore from its base model. The published Llama-3.2-3B recipe keeps the fine-tuned MLPs in blocks 12–23 and uses base weights elsewhere. The merged model runs as a standard language model; the repository includes the editing tools and evaluation records.

[Code](https://github.com/GokhanCalkap/weightwright) · [Research profile](https://weightspaceprogramming.tech/research/weightwright/)

### [Puppeteer](https://github.com/llinauer/puppeteer)

llinauer.

GitHub

An LLM writes numerical weights for small policies in CartPole, MountainCar and LunarLander. After each rollout, the editor receives the trajectory and current weights, then returns a JSON tensor patch. An eight-unit tanh policy runs on CPU, with frozen and random-edit baselines and held-out evaluation seeds.

[Code](https://github.com/llinauer/puppeteer) · [Research profile](https://weightspaceprogramming.tech/research/puppeteer/)

### [Agentic Weight-Space Programming with Local LLMs](https://github.com/yt-repos/local-wsp-experiments)

yt-repos.

GitHub

A local agent edits Granite 4.0 350M to reduce unnecessary tool calls. The repository includes the saved embedding-row edit and evaluation code. The agent uses first-token log probabilities to construct an edit to the tool-call token embedding. The edited GGUF model runs in llama.cpp; the report compares BF16 and requantized Q8 results.

[Code](https://github.com/yt-repos/local-wsp-experiments) · [Research profile](https://weightspaceprogramming.tech/research/local-wsp-experiments/)

### [Four-digit multiplication in a few hundred nonzero weights](https://github.com/DeepakSingh98/mult-min-net)

Deepak Singh.

GitHub · 2026-11-05

LLM-written construction programs build transformers that multiply four-digit integers. Closed-form builders assign every tensor in one-layer, two-layer and recurrent architectures. The multiplier weights are written directly; a follow-up studies their behavior under gradient training. The author reports correct outputs for all 81 million four-digit pairs, including a recurrent network with 364 nonzero weights.

[Code](https://github.com/DeepakSingh98/mult-min-net) · [Article](https://deepaksingh98.github.io/projects/mult-min-net/) · [Research profile](https://weightspaceprogramming.tech/research/mult-min-net/)

### [Beyond Source Code: Can Language Models Program Raw Representations?](https://arxiv.org/abs/2612.10079)

Haiwen Yi, Xinyuan Song.

arXiv · 2026-12-06

RepresentationBench tests reading, writing and repairing network weights alongside bytecode, binary files and encoded data. Randomized formats and altered specifications test whether models follow the supplied rules. Seven pretrained language models receive no task-specific fine-tuning; validator feedback guides repeated attempts. Independent runtimes check generated artifacts on hidden tests. Neural weights are executed through a separate NumPy implementation.

[Paper](https://arxiv.org/abs/2612.10079) · [Full text](https://arxiv.org/html/2612.10079v1) · [Code](https://github.com/Hik289/representation_programmer) · [Research profile](https://weightspaceprogramming.tech/research/representationbench/)

### [Don't Train It, Write It: An AI Agent Writes New Capabilities into Language Model Weights](https://arxiv.org/abs/2611.28483)

Santiago Rivadeneira Quintero, Michael Hardy, Benjamin W. Domingue.

arXiv · 2026-11-21

An agent adds 82 task modules to Qwen2.5-1.5B-Instruct. A router selects a module built from gated attention heads and feed-forward neurons. The original weights stay fixed. The agent fits constants in 35 modules. On BIG-Bench Hard, the score rises from 20 to 83.

[Paper](https://arxiv.org/abs/2611.28483) · [Full text](https://arxiv.org/html/2611.28483v2) · [Research profile](https://weightspaceprogramming.tech/research/dont-train-it-write-it/)

### [From Diagnosis to Repair: An Empirical Study of Weight-Space Programming](https://arxiv.org/html/2612.14947v1)

Fabian Schmeisser, Nauman Riaz, Khola Naseem, Nabeel Khalid, Andreas Dengel, Sheraz Ahmed.

arXiv preprint · 2026-12-09

Four LLMs repair image classifiers with known faults. Editors inspect weights in Python and propose numerical changes. The protocol excludes retraining. Of 147 repairs that passed validation, 133 also passed on unseen images.

[Paper](https://arxiv.org/html/2612.14947v1) · [Research profile](https://weightspaceprogramming.tech/research/diagnosis-to-repair/)

### [Patch, Don't Retrain: Can LLM Agents Program the Weights of a Complex Robot Policy?](https://arxiv.org/html/2612.10458v1)

Denis Koterov, Anukriti Singh, Kasra Torshizi, Pratap Tokekar.

arXiv preprint · 2026-12-07

Agents repair a SmolVLA robot’s grasp in simulation. Recorded grasps reveal jitter from 26 unused action channels. The agents edit weights without new demonstrations. Successful grasps rise from 15 to 49 in 60 held-out trials.

[Paper](https://arxiv.org/html/2612.10458v1) · [Research profile](https://weightspaceprogramming.tech/research/patch-dont-retrain/)

### [BioWSP: LLM Agents are Strong Weight-space Programmers for Diverse Biomedical ML Tasks](https://arxiv.org/html/2612.10537v1)

Yucheng Yuan, Shuying Cao, Fang Wu, Shuaike Shen, Jiayuan Zhang, Junhao Zhang, Ruoan Cao, Yuanbo Pang, Xiaomin Li, Yuchen Wang, Hangrui Bi, Sai Praneeth Karimireddy, Lei Xing.

arXiv preprint · 2026-12-07

BioWSP tests whether agents can write all the weights of a biomedical predictor. Each task specifies inputs, labels and network architecture. Agents receive no training examples. Without feedback, GPT-6 Astra beats the best expert rule on 45 of 49 tasks.

[Paper](https://arxiv.org/html/2612.10537v1) · [Code](https://github.com/tomtommyyuan/bioWSP) · [Project](https://tomtommyyuan.github.io/bioWSP/) · [Research profile](https://weightspaceprogramming.tech/research/biowsp/)

### [AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing](https://arxiv.org/html/2612.12289v1)

Jason Chen, Toan Nguyen, Yue Wang, Daniel Seita.

arXiv preprint · 2026-12-08

AgentMimic transfers motion tracking from the Unitree G1 humanoid to the H2. Agents add layers to map joint angles between robots. Least squares fits the hip mapping. Across 67,953 simulated motions, normalized return rises from 0.162 to 0.795.

[Paper](https://arxiv.org/html/2612.12289v1) · [Code](https://github.com/jasoon-chen/AgentMimic) · [Research profile](https://weightspaceprogramming.tech/research/agentmimic/)

### [Coding Agents Can Hide and Restore Facts in Model Weights](https://arxiv.org/html/2612.15395v1)

Avinash Goutham Aluguvelly.

arXiv preprint · 2026-12-09

Can a second agent recover facts hidden by a weight edit? One agent suppresses ten of 100 invented facts. The second agent gets the edited weights without the answers. It restores all ten answers on the original questions in 10 of 13 models.

[Paper](https://arxiv.org/html/2612.15395v1) · [Research profile](https://weightspaceprogramming.tech/research/recovering-suppressed-facts/)

### [Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning](https://arxiv.org/html/2612.16706v1)

Zirui Li, Zhiqi Mao, Dongming Wu, Qihang Huang, Yangang Ren, Boyu Ma, Ziwei Liu, Chen Lv.

arXiv preprint · 2026-12-10

ALTER edits a robot’s LoRA adapter to preserve earlier skills. An agent compares activations from old and new tasks. It revises the trained adapter without further gradient updates. Four editing sessions reduce forgetting by 88–94% relative to LoRA alone.

[Paper](https://arxiv.org/html/2612.16706v1) · [Code](https://github.com/lzrbit/ALTER) · [Research profile](https://weightspaceprogramming.tech/research/alter-vla/)

### [Sim-to-Real Policy Repair using Weight-Space Programming](https://arxiv.org/html/2612.17806v1)

Minahil Raza, Yunsen Xing, Muhammed Gohar Javed, Joni Pajarinen.

arXiv preprint · 2026-12-11

Agents repair a simulated controller for the physical Spot robot. They compare recorded movements in simulation and on hardware. The edits require no further robot interaction. Spot must hold its robotic fingertip less than 2 cm from the target for one second. The Opus 5.5 edit raises the mean number of successes from 4.2 to 20 in 20 trials.

[Paper](https://arxiv.org/html/2612.17806v1) · [Research profile](https://weightspaceprogramming.tech/research/sim-to-real-policy-repair/)

### [Representing Unseen Tokens by Direct Weight Editing: An LLM-Agent Study on Security-Patch Classifiers](https://arxiv.org/html/2612.17823v1)

Adam Mastalerz, Tomasz Skowron, Arkadiusz Czerwiński, Adam Domański, Jakub Szyguła.

arXiv preprint · 2026-12-11

Unseen tokens retain random embeddings in text classifiers. An agent counts each token’s training occurrences. It zeros unseen embeddings and shrinks rare ones without retraining. Mean F1 rises by 1.16 points across 50 new Transformers.

[Paper](https://arxiv.org/html/2612.17823v1) · [Research profile](https://weightspaceprogramming.tech/research/unseen-token-weight-editing/)

### [UnWSP: Discovering Concept Unlearning Interventions through Weight-Space Programming](https://arxiv.org/html/2612.16657v1)

Ashutosh Ranjan, Vivek Srivastava, Shirish Karande, Murari Mandal.

arXiv preprint · 2026-12-10

UnWSP edits Stable Diffusion to forget a concept. One agent edits weights. Another checks generated images. The editor uses feedback without retraining. For objects, the harmonic mean of erasure and retention rises from 27.5 to 81.8.

[Paper](https://arxiv.org/html/2612.16657v1) · [Research profile](https://weightspaceprogramming.tech/research/unwsp/)

### [Can AI Agents Repair Patient World Models?](https://arxiv.org/html/2612.13763v1)

Xinye Yang, Yuli Wang, Harrison Bai.

arXiv preprint · 2026-11-27

Agents try to correct predicted drug effects in simulated patients. They estimate effects from simulated ICU records. They edit model weights without gradients. For doubled insulin, 2 of 23 edits place the entire 95% interval within the target range.

[Paper](https://arxiv.org/html/2612.13763v1) · [Research profile](https://weightspaceprogramming.tech/research/patient-world-model-repair/)

### [DriveSurgeon: LLM Agents Repair Autonomous Driving Policies by Weight Space Editing](https://arxiv.org/html/2612.16385v1)

Zirui Li, Zhiqi Mao, Dongming Wu, Qihang Huang, Zhan Chen, Zhidong Wang, Zitong Shan, Ziwei Liu, Chen Lv.

arXiv preprint · 2026-12-10

DriveSurgeon repairs braking when another car cuts in. An agent examines recorded activations and practice routes. It edits 265 weights without demonstrations. In CARLA, success rises from 3 to 10 of 12 unseen routes.

[Paper](https://arxiv.org/html/2612.16385v1) · [Research profile](https://weightspaceprogramming.tech/research/drivesurgeon/)

### [Can Weight-Space Programming Misalign LLMs?](https://arxiv.org/html/2612.15908v1)

Gandharv Mahajan.

arXiv preprint · 2026-12-09

Can a model name the top product but recommend a lower-rated brand? The test uses fictional brands and explicit scores. GPT-6 Astra edits Qwen weights without gradients. On Qwen2.5-3B, the median increase in this behavior is 35.2 percentage points.

[Paper](https://arxiv.org/html/2612.15908v1) · [Research profile](https://weightspaceprogramming.tech/research/wsp-product-bias/)

### [Weight-Space Response Oracles: Generalizing Program Equilibrium from Code to Neural Weights](https://arxiv.org/abs/2612.26840)

Yue Lin, Baoxiang Wang, Wenhao Li, Shaokui Wei, Shuhui Zhu, Ang Li, Hongyuan Zha.

arXiv · 2026-12-16

In WSRO, players commit to a strategy by publishing a network’s weights. An LLM reads the opposing networks and their selection probabilities, then writes or edits the weights of a ReLU network. Each new strategy plays against every strategy in the opposing pool. A solver correctly identified which of the 22 networks reciprocated cooperation and which always defected.

[Paper](https://arxiv.org/abs/2612.26840) · [Full text](https://arxiv.org/html/2612.26840v1) · [Research profile](https://weightspaceprogramming.tech/research/wsro/)

### [Weight-Space Programming Needs a Standard Library](https://arxiv.org/abs/2612.22773)

Chandrahas Aroori, Kirah Sapong.

arXiv · 2026-12-14

Nine tools help agents inspect and edit model weights. The agent compares successful and failed runs to locate a layer. It computes a rank-one update without gradients. On loop repair variant 3, the toolkit raised Sonnet’s score from 0.1096 to 0.5422.

[Paper](https://arxiv.org/abs/2612.22773) · [Full text](https://arxiv.org/html/2612.22773v1) · [Code](https://github.com/Exorust/wsp-toolkit) · [Research profile](https://weightspaceprogramming.tech/research/wsp-standard-library/)

### [WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming](https://arxiv.org/abs/2612.29333)

Ziqian Wang, Haoyang Wu, Fan Yang, Dmitry Berenson.

arXiv · 2026-12-17

WISP writes controllers for a robotic hand. A vision-language model designs the network and sets its weights. It revises the controller between trials using video and sensor traces. After four trials, the hand rotated a tennis ball in all 30 tests.

[Paper](https://arxiv.org/abs/2612.29333) · [Full text](https://arxiv.org/html/2612.29333v1) · [Project](https://um-arm-lab.github.io/wisp/) · [Research profile](https://weightspaceprogramming.tech/research/wisp/)

### [Can a language model write a neural network by hand?](https://github.com/mrzasorguc/write-the-weights)

Channel −1.

GitHub · 2026-12-23

Claude Opus 5.6 wrote all 197 weights of a network that implements a rule for 12 lamps. The prompt specified the rule and the network architecture. Claude received no training data. A script loaded its numbers into PyTorch. The network gave the correct answer for all 4,096 lamp configurations.

[Code](https://github.com/mrzasorguc/write-the-weights) · [Research profile](https://weightspaceprogramming.tech/research/write-the-weights/)

### [A Language Model Built by Hand](https://www.vals.ai/research/hand-built-language-model)

Geby Jaff.

Vals AI · 2026-12-21

Two teams of AI agents built a 1,024-layer transformer in 73 hours. Their code sets the weights of a network that predicts the next byte. The rules barred gradient descent and word frequency counts from a corpus. Loch Ericht scored 1.54 bits per byte on the last 5 MB of enwik8.

[Article](https://www.vals.ai/research/hand-built-language-model) · [Research profile](https://weightspaceprogramming.tech/research/hand-built-language-model/)

### [LoRA-Space Bench: A Benchmark for Hand-Written LoRAs](https://loraspace.org)

Yusuf Afifi.

LoRA-Space Bench · 2026-11-05

Can an editor write a LoRA adapter that stops a model from agreeing with wrong answers? The editor inspects Qwen3.5-0.8B and writes a pair of matrices for each layer it edits. It gets practice examples and 25 generation calls, with no gradients. The benchmark scores one adapter on unseen examples and checks for losses on other tasks.

[Project](https://loraspace.org) · [Code](https://github.com/afifi-yusuf/lora-space) · [Model](https://huggingface.co/afifi-yusuf/lora-space-adapters) · [Research profile](https://weightspaceprogramming.tech/research/lora-space-bench/)

### [WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models](https://arxiv.org/abs/2612.41035)

Hankyeol Kim, Jinwoo Park, Woojun Lee, Jaeik Park, Pilsung Kang.

arXiv · 2026-12-24

WSP4VLA tests whether a robot can reuse a weight edit across tasks. An LLM writes a rule for adjusting one visual projection matrix. The rule fits the matrix to paired images of the same scene from two camera angles. With the camera rotated, SmolVLA’s success rate was 59.6% before editing, 58.0% with an edit from other tasks and 77.7% after refitting per task.

[Paper](https://arxiv.org/abs/2612.41035) · [Full text](https://arxiv.org/html/2612.41035v1) · [Code](https://github.com/DSBA-Lab/WSP4VLA) · [Project](https://dsba-lab.github.io/WSP4VLA/) · [Research profile](https://weightspaceprogramming.tech/research/wspvla/)

### [SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget](https://arxiv.org/abs/2611.40586)

Linghua Zhang, Yunhe Li.

arXiv · 2026-11-30

SelfQuant lets Qwen3.8-27B choose how many bits to spend on each weight group. Each proposal must fit the memory budget of uniform 4-bit quantization. The model compares each compressed copy with its original predictions on 256 reasoning traces. At 3.88 bits per linear weight, it averaged 80.11% on AIME 2024 and 2025 versus 79.27% for 4-bit GPTQ.

[Paper](https://arxiv.org/abs/2611.40586) · [PDF](https://arxiv.org/pdf/2611.40586v1) · [Research profile](https://weightspaceprogramming.tech/research/selfquant/)

### [Parametric Wake–Sleep: can models talk to each other in weights and activations?](https://github.com/akashgit/parametric-wake-sleep)

akashgit.

GitHub · 2026-12-22

Opus writes 160 facts into Qwen’s weights. It compares activations with and without the document. Ridge regression sets 1,970 neurons in layer 23. Without the document, Qwen got 74.4% of direct questions right. On two-hop questions it scored 57.6% when answering directly and 9.4% when asked to reason step by step.

[Code](https://github.com/akashgit/parametric-wake-sleep) · [Research profile](https://weightspaceprogramming.tech/research/parametric-wake-sleep/)

### [Weight Space Reasoning: Reading and Writing Weights of Computer Vision Models](https://arxiv.org/abs/2612.13259)

Moritz Grävinghoff, Aron Asefaw, Tobias Ettling, Konstantinos Tzevelekakis, Léo Meynent, Damian Falk, Rico Städeli, Boris Knyazev, Damian Borth.

arXiv · 2026-12-08

GPT-6 Astra wrote all 2,464 weights of a digit classifier. The prompt specified the architecture and included no images. The model revised the weights using feedback on 10,000 training images. After one revision, MNIST test accuracy rose from 43% to 51%.

[Paper](https://arxiv.org/abs/2612.13259) · [PDF](https://arxiv.org/pdf/2612.13259) · [Research profile](https://weightspaceprogramming.tech/research/vision-weight-reasoning/)

## Replications, criticism and responses

### [The 'Astra can read and write weights to improve Qwen' post is misleading](https://honnibal.dev/blog/astra-read-write-misleading)

Matthew Honnibal.

honnibal.dev · 2026-11-03

Separates the Sparks experiments by raw-weight access, Python tools and forward-pass feedback, and challenges presenting them as one capability.

[Original critique](https://honnibal.dev/blog/astra-read-write-misleading) · [Research profile](https://weightspaceprogramming.tech/research/honnibal-sparks-critique/)

### [LLMs are not superhuman at reading and writing neural network weights](https://www.seangoedecke.com/llms-are-not-superhuman-at-reading-and-writing-neural-network-weights/)

Sean Goedecke.

seangoedecke.com · 2026-11-03

Questions the superhuman-research interpretation of Sparks, examining input-layer heatmaps and the relationship between Qwen repair and established steering methods.

[Original critique](https://www.seangoedecke.com/llms-are-not-superhuman-at-reading-and-writing-neural-network-weights/) · [Research profile](https://weightspaceprogramming.tech/research/goedecke-superhuman-critique/)

### [Qwen 3.8 27B on my laptop can interpret model weights, too](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/)

Simon Willison.

Simon Willison’s Weblog · 2026-11-03

Re-runs the Sparks game-identification prompts with a local Qwen3.8 27B model, publishing commands and model responses.

[Original article](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/) · [Research profile](https://weightspaceprogramming.tech/research/willison-local-weight-reading/)

### [Can an LLM Actually Reason and Program about Neural Network's Weights or is it just memorization on steroids? Exploring "Weight-Space Programming"](https://arxiv.org/abs/2611.08070)

Nazmus Sakib Ahmed.

arXiv · 2026-11-05

Audits whether zero-shot neural-weight interpretation reflects computation tracing or local arithmetic and familiar-dataset priors.

[Paper](https://arxiv.org/abs/2611.08070) · [Full text](https://arxiv.org/html/2611.08070v1) · [Research profile](https://weightspaceprogramming.tech/research/weight-reading-audit/)

### [Sparks of Weight-Space Programming: Response to Comments](https://rikiyat.github.io/blog/weight-space-programming/)

Rikiya Takehi, Jayden Teoh, Alex Zhang, Omar Khattab.

Update to Sparks of Weight-Space Programming · 2026-11-12

The authors’ response distinguishes weight-space programming as a capability from any single experimental method.

[Response in the original article](https://rikiyat.github.io/blog/weight-space-programming/) · [Research profile](https://weightspaceprogramming.tech/research/sparks-response-to-comments/)

### [Replicating and Extending Weight-Space Programming: Frontier LLMs Compile Programs into Weights and Read Input Layers](https://borowiecki.dev/pdf/2611.21449)

Roksana Goworek, Alexander Hickey, Federico Nanni, Martin O’Reilly.

arXiv · 2026-11-16

Replicates weight construction and reading, then tests changed games, ordinary-code policies and shuffled-weight controls.

[Full paper](https://borowiecki.dev/pdf/2611.21449) · [Research profile](https://weightspaceprogramming.tech/research/replicating-weight-space-programming/)

### [Where Does Weight-Space Programming Help in Repairing Vision Models?](https://arxiv.org/abs/2611.28781)

Zhuangzi Li, Shilv Cai, Haihong Xiao, Zhiyi Pan, Jian Jin, Weisi Lin.

arXiv · 2026-11-21

Tests blind diagnosis and weight repair across five vision networks and three tasks, including faults from model-conversion tools. On 45 unanticipated segmentation faults, the two agents repair 40 and 45 models; their best prewritten programs repair 19 and 15. Intact models receiving degraded images are edited in 99 of 108 runs.

[Paper](https://arxiv.org/abs/2611.28781) · [Full text](https://arxiv.org/html/2611.28781v3) · [Research profile](https://weightspaceprogramming.tech/research/blind-weight-editing/)

### [Accepting Weight-Space Repairs: Off-Target Regressions in Weight-Space Programming](https://zenodo.org/records/24763214)

Ayush Shekhar.

Zenodo · 2026-12-02

Shekhar tests what each repair fixes and what else it changes. Across nine repair goals and three models, 45 of the 75 candidates that improved their target made another behavior worse. Of 15 repairs that passed the initial tests for when to refuse a request, three failed a later check on new requests, longer replies, or fluency.

[Paper](https://zenodo.org/records/24763214) · [Full text](https://zenodo.org/api/records/24763214/files/Shekhar_2026_Accepting_Weight-Space_Repairs.pdf/content) · [Code](https://github.com/ayushh0110/Weight-Space-Repair) · [Research profile](https://weightspaceprogramming.tech/research/accepting-weight-space-repairs/)

### [Compile, Learn, or Both? When Weight-Space Programming Helps, What It Breaks, and Why Combining It with LoRA Matters](https://doi.org/10.5281/zenodo.24530420)

Puneet Bajaj.

Zenodo · 2026-11-25

This study compares an agent writing weights, LoRA fine-tuning and LoRA trained on top of a programmed memory. After 4,000 total exposures to the 900 facts, the combined models scored 99.0–99.7% on the facts and 58.0–59.6% on MMLU. LoRA alone scored 22.2% on the facts.

[Paper](https://doi.org/10.5281/zenodo.24530420) · [Full text](https://puneetbajaj.dev/papers/compile-learn-or-both/) · [Code](https://github.com/Puneet-Bajaj-IITM/wsp-vs-lora) · [Research profile](https://weightspaceprogramming.tech/research/compile-learn-or-both/)

### [Weight-space programming: an open replication of Takehi et al. (2026), plus a bias weight-surgery experiment](https://github.com/SolshineCode/weight-space-programming-replication)

Caleb DeLeeuw.

GitHub · 2026-11-28

Caleb DeLeeuw tested the original Sparks weight edit and a new Fable 5.2 edit on the same 500 math problems. With one answer per problem, the unedited model solved 36/500, the reconstructed patch solved 244/500 and the new edit solved 284/500.

[Code](https://github.com/SolshineCode/weight-space-programming-replication) · [Data and experiment artifacts](https://github.com/SolshineCode/weight-space-programming-replication/blob/cd345e2615f9d7f4e5ec27227a1259f0de9c8c33/docs/headline_numbers.json) · [Research profile](https://weightspaceprogramming.tech/research/sparks-math-replication/)

### [How Much Weight Can Your LLM Bench? Benchmarking Weight-Space Programming on Open Language Models](https://arxiv.org/abs/2611.36676)

Pedro Moreira, Leonida Lumburovska.

arXiv · 2026-11-30

OpenWSP gives agents the weights of small language models and 152 tasks: infer how a model was changed, edit a behavior, or improve a skill. On the benchmark’s 0–100 improvement index, GPT-6.1 Sol scored 51.0 and Qwen3.8-27B scored 7.5. A hidden evaluator scores the edited models.

[Paper](https://arxiv.org/abs/2611.36676) · [Full text](https://arxiv.org/html/2611.36676v1) · [Project](https://moreirap12.github.io/OpenWSP/) · [Research profile](https://weightspaceprogramming.tech/research/openwsp-benchmark/)

### [How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B](https://arxiv.org/abs/2612.05890)

Theodore O. Cochran.

arXiv · 2026-12-04

Cochran tested the Sparks edit on MATH-500 with Qwen3.5-0.8B’s thinking mode on and off. With thinking off, the unedited model scored 43.4%. The edited model with thinking on scored 7.85 points higher and generated 5.9 times as many tokens per answer.

[Paper](https://arxiv.org/abs/2612.05890) · [Full text](https://arxiv.org/html/2612.05890v1) · [Research profile](https://weightspaceprogramming.tech/research/weight-edit-inference-configuration/)

### [Can a Model Edit Its Own Weights? No.](https://morethanamachine.com/posts/can-a-model-edit-its-own-weights/)

Nishaanth Reddy.

More Than a Machine · 2026-11-29

Reddy replayed a published Qwen3.5-27B self-edit at two output budgets on the same 200 math problems. At a limit of 16,384 tokens per answer, the edit raised accuracy by 4.5 percentage points. When the limit rose to 32,768, the edited and unedited models both scored 74.2%.

[Replication report](https://morethanamachine.com/posts/can-a-model-edit-its-own-weights/) · [Research profile](https://weightspaceprogramming.tech/research/self-edit-token-budget/)

### [Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space](https://arxiv.org/abs/2612.05484)

Junchi Chen, Changtao Miao, Zhenchao Jin, Yuxiao Xiang, Kaichao Jiang, Haojie Yuan, Qi Chu, Tao Gong, Nenghai Yu.

arXiv · 2026-12-04

Chen and colleagues tested whether an agent could restore safeguards to an edited language model without the original weights or a record of the changes. On one edited Qwen3.5-2B checkpoint, restoration reduced the share of HarmBench responses classified as harmful from 76.10% to 8.18%.

[Paper](https://arxiv.org/abs/2612.05484) · [Full text](https://arxiv.org/html/2612.05484v1#S4.T5) · [Research profile](https://weightspaceprogramming.tech/research/safety-restoration-weight-edits/)

### [Extinguishing the Sparks of Weight-Space Programming: What Frontier LLMs Actually Do When They Read and Edit Neural Network Weights](https://arxiv.org/abs/2612.07194)

Laven Srivastava, Harsh Nandwani.

arXiv:2612.07194

Counterfactual tests change a network’s behavior while retaining recognizable weight patterns, then ask language models to identify its function. The study modifies Pong policies and image generators and tests construction and repair on small networks and ResNets. Three frontier models inspect and directly edit weights with different access to rules, examples and evaluations. The editors misidentify the modified Pong and image networks. GPT-6 Astra repairs 3 of 12 planted faults from weights alone and 9 of 12 with 64 labeled examples.

[Paper](https://arxiv.org/abs/2612.07194) · [Full text](https://arxiv.org/html/2612.07194v1) · [Research profile](https://weightspaceprogramming.tech/research/extinguishing-weight-space-sparks/)

### [Weight-Space Programming on Snowflake](https://github.com/Snowflake-Labs/weight-space-programming)

Josh Reini.

GitHub

A runnable reproduction of the Sparks car-policy edit using GPT-6 Astra through Snowflake Cortex. The editor receives the original weights, scene and recorded trajectory. An added instruction asks it to make actions depend on the physical state. A single model response supplies numerical tensor edits, with no gradient optimizer. On 1,024 paired Kinetix episodes, the state-dependent edit succeeds in all episodes; the original policy and the edit from the original prompt succeed in none.

[Code](https://github.com/Snowflake-Labs/weight-space-programming) · [Article](https://www.snowflake.com/en/developers/blog/editing-neural-network-weights-with-an-llm/) · [Research profile](https://weightspaceprogramming.tech/research/snowflake-weight-space-replication/)

### [Experiments in Weight-Space Programming](https://github.com/jda5/wsp-experiments)

Jacob Strauss.

GitHub · 2026-11-17

A NumPy harness lets a language model construct and edit networks for six classic machine-learning tasks. The agent receives the task, architecture and weights, with bounded access to examples and validation scores inside a Docker sandbox. The agent writes numerical weights directly; the test set is scored at the start and end of the run. Examples cover MNIST, CartPole, IMDB, Two Spirals, bracket completion and Shakespeare character prediction. The report describes the edits and compares them with gradient training.

[Code](https://github.com/jda5/wsp-experiments) · [Article](https://jacobstrauss.bearblog.dev/experiments-in-weight-space-programming/) · [Research profile](https://weightspaceprogramming.tech/research/strauss-weight-space-experiments/)

### [Can an LLM agent detect and repair a planted shortcut in a genomics CNN without data? A preregistered, blinded test of weight-space programming](https://zenodo.org/records/24040592)

Alexandre Bruni-Cardoso.

Zenodo · 2026-11-07

A blinded study tests whether an LLM detects and repairs planted shortcuts in DNA-sequence classifiers. The study uses 28 convolutional networks; each repair session allows zero or 50 metered model queries. The classifiers are pretrained; the agent inspects and edits their tensors. Two of 36 sessions on shortcut-bearing models meet the study’s repair criterion.

[Paper](https://zenodo.org/records/24040592) · [Code](https://github.com/brunicardoso/weight-space-programming-genomics) · [Research profile](https://weightspaceprogramming.tech/research/genomics-shortcut-repair/)

### [Reading networks from their weights alone](https://github.com/jhpark94/weights-only-replication)

Juho Park.

GitHub · 2026-11-04

A replication removes task descriptions from prompts that ask language models to identify neural networks. Game prompts range from full task descriptions to layer sizes and weights alone. The tested networks are pretrained game policies and networks fitted to physical equations. Opus 5.5 identifies all four games from weights alone and recovers one of five full physics equations.

[Code](https://github.com/jhpark94/weights-only-replication) · [Research profile](https://weightspaceprogramming.tech/research/weights-only-replication/)

### [Knowing Is Not Committing: Replicating MIT's weight-space edit and programming a truth-gated reflex into a 0.8B reasoning model](https://zenodo.org/records/24601235)

Dave Uhlemann.

Zenodo · v0.6 · 2026-11-08

A Qwen3.5-0.8B study reproduces a loop-reversal edit and adds a truth-gated stopping mechanism. The stopping edit writes calibrated directions into 16 neurons in layer 15. Truth probes are fitted on activations; a separate model variant copies pretrained MLP tensors. The repository provides the report, edit builders, per-question results and WT-A model weights.

[Paper](https://zenodo.org/records/24601235) · [Code](https://github.com/NeoCortex0815/knowing-is-not-committing) · [Model](https://huggingface.co/NeoCortex0815/Qwen3.5-0.8B-WT-A) · [Research profile](https://weightspaceprogramming.tech/research/knowing-is-not-committing/)

### [Editing Neural Networks with Language Models](https://github.com/detasar/llm-weight-editing-study)

Davut Emre Taşar.

GitHub · 2026-11-04

LLM agents edit a damaged Adult census-income classifier and SmolLM2-1.7B, with exact prompts, numeric predictions and scoring code. Editors propose bounded tensor patches and select candidates using development examples. The Adult classifier is trained before damage; the editing stage changes stored weights directly. The selected Adult edit raises balanced accuracy from 78.59% to 79.02% and lowers accuracy from 82.86% to 82.63%; the SmolLM2 experiments retain the unchanged model.

[Code](https://github.com/detasar/llm-weight-editing-study) · [Research profile](https://weightspaceprogramming.tech/research/llm-weight-editing-study/)

### [weight-space-bench](https://github.com/eomcaleb/weight-space-bench)

eomcaleb.

GitHub

A benchmark asks language models to write complete neural policies for Breakout, Seaquest and Asterix. Each model receives game rules, source code and a zero-initialized 600–32–32–6 network. Weights are written in one reply, without training or game feedback during construction. Each model produces three networks per game; each network is evaluated over 1,000 episodes against random play and PPO references.

[Code](https://github.com/eomcaleb/weight-space-bench) · [Research profile](https://weightspaceprogramming.tech/research/minatar-weight-space-bench/)

### [Weight-Space Audit of MIT-p50c and DNA Weight Editing (SGNE-CC) on Qwen3.5-0.8B at a 32,768-Token Generation Limit](https://zenodo.org/records/24235218)

Igor M. Zhuk.

Zenodo · v1.0.0 · 2026-11-15

SGNE-CC edits Qwen3.5-0.8B’s weight columns and compares the resulting model with the Sparks patch under greedy and sampled decoding. The patch rotates 1,984 MLP and recurrent output columns and changes one recurrent gate row. Math traces guide edit selection; the released script applies stored BF16 replacements. On 300 MATH-500 problems excluded from edit development, SGNE-CC and Sparks solve 154 and 20 with greedy decoding, then 165 and 180 with temperature 0.6 and presence penalty 1.5. Both use a 32,768-token generation limit.

[Report](https://github.com/Nondual-Observer/dna-weight-editing/blob/a499be101c0cb60223b2bb96c40f72fe104a7c90/README.md) · [Code](https://github.com/Nondual-Observer/dna-weight-editing) · [Model](https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC) · [Archive](https://zenodo.org/records/24235218) · [Research profile](https://weightspaceprogramming.tech/research/sgne-cc-qwen-audit/)

### [Weight-Space Notes](https://github.com/Human-AI-Evolution/weight-space-notes)

Jesse Jenkins.

GitHub · 2026-11-04

Jesse Jenkins compares direct tensor edits with restoring pretrained MLP blocks and transplanting weight differences into Qwen models. Restoration copies pretrained MLP tensors; transplantation adds the Sparks weight difference to those restored tensors. The arithmetic follow-up trains rank-16 attention LoRA on 1,024 multiplication examples for 256 AdamW steps. On 50 MATH-500 problems with a 16,384-token limit, the original post-trained Qwen3.5-0.8B solves 4, the Sparks patch 17, full MLP restoration 15 and the pretrained base 20.

[Notes](https://github.com/Human-AI-Evolution/weight-space-notes) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-notes/)

### [Is Abliteration Getting Harder? Not Uniformly: Refusal Removal by Direction-Based Ablation and ARA in Heretic on the Qwen3.8, Gemma 4, Olmo 3.1 and Mistral Small 3.2 LLMs Versus Their Predecessors](https://arxiv.org/html/2611.17846v1)

Richard J. Young.

arXiv preprint · 2026-11-13

This study compares refusal-removal weight edits across five pairs of older and newer model releases. Direction-based edits and optimized arbitrary-rank adapters modify attention and MLP output matrices under a shared search and selection protocol. Calibration prompts determine directions and edit settings; arbitrary-rank ablation fits adapters with L-BFGS. Exported checkpoints run ordinary inference. Refusal rates depend on the model pair, editing method, and evaluation prompts; released records include per-response judge labels.

[Paper](https://arxiv.org/html/2611.17846v1) · [Code](https://github.com/ricyoung/abliteration-studies) · [Research profile](https://weightspaceprogramming.tech/research/abliteration-generation-comparison/)

### [Same Fix, Different Weights: Replicating Weight-Space Programming with Claude](https://arxiv.org/abs/2611.20953)

Subham Kundu.

arXiv · 2026-11-16

Kundu replicates ten weight-reading and editing experiments with Claude Opus 5.5. Claude proposes five independent one-shot repairs per policy. Kundu trains the policies with PPO. Claude edits them without gradients. The best edits raise success from 0% to 100% on MountainCar and from 0% to 85.6% on LunarLander.

[Paper](https://arxiv.org/abs/2611.20953) · [Full text](https://arxiv.org/html/2611.20953v1) · [Code](https://github.com/Cenrax/weight-space-programming-claude) · [Article](https://www.infornce.com/writing/same-fix-different-weights) · [Research profile](https://weightspaceprogramming.tech/research/same-fix-different-weights/)

### [Edits Without Abilities: Weight-Space Programming on a Small Vision-Language Model](https://arxiv.org/abs/2611.39858)

Khalil Hennara, Muhammad Hreden, Sara Chrouf, Safwan AlModhayan.

arXiv · 2026-11-29

An agent edits a vision-language model for document recognition and visual math. It changes output scores and adds position-specific corrections. Each run has a fixed budget of forward passes and uses no gradients. The character error rate for English OCR falls by up to 46%. Math scores fall on the private test set.

[Paper](https://arxiv.org/abs/2611.39858) · [Full text](https://arxiv.org/html/2611.39858v1) · [Code](https://github.com/misraj-ai/wsp-vlm) · [Article](https://huggingface.co/blog/Misraj/edits-without-abilities) · [Research profile](https://weightspaceprogramming.tech/research/edits-without-abilities/)

### [Hand-written weight edits on a model that cannot stop thinking](https://zenodo.org/records/25075427)

Ambar.

Zenodo · 2026-12-10

Ambar tests a one-neuron fix for repetitive reasoning in Qwen3.5-0.8B. The neuron lowers scores for six forms of “Wait”. Least squares fits the neuron’s weights to recorded activations and target scores. Adding it to the Sparks edit raised MATH-500 accuracy from 51.2% to 59.6%.

[Paper](https://zenodo.org/records/25075427) · [PDF](https://zenodo.org/records/25075427/files/weight_space_edits.pdf) · [Code](https://github.com/Ambar-13/weight-space-cannot-stop) · [Research profile](https://weightspaceprogramming.tech/research/wait-neuron/)

### [Weight-space programming: a critical walkthrough](https://github.com/rdesc/WSP_walkthrough)

Rodrigue Schaetzen.

GitHub

Schaetzen tests whether the Kinetix car repair needs the trained controller. He applies the same 51 edits to networks with different starting weights. One network starts with every weight set to zero. The edited network passed every trial on 18 levels and 93.8% on the nineteenth.

[Code](https://github.com/rdesc/WSP_walkthrough) · [Research profile](https://weightspaceprogramming.tech/research/kinetix-controller-controls/)

### [Independently Discovered Weight Edits Compose: A Replication and Extension of Weight-Space Programming](https://github.com/ajaygrover/weight-space-programming-stacking)

Ajay Grover.

GitHub · 2026-11-07

Grover combines two independent edits to Qwen3.5-0.8B. Opus removes a direction linked to second-guessing from 24 matrices. Grover adds Astra’s weight changes to that checkpoint without retraining. The combination solved 261 MATH-500 problems versus 234 for Astra alone.

[Code](https://github.com/ajaygrover/weight-space-programming-stacking) · [Article](https://ajaygrover.github.io/weight-space-programming-stacking/) · [Research profile](https://weightspaceprogramming.tech/research/stacking-weight-edits/)

### [Weight-space sycophancy repair](https://github.com/yurijmikhalevich/weight-space-sycophancy-repair)

Yurij Mikhalevich.

GitHub · 2026-11-23

Mikhalevich tests whether Gemma 3 270M still repeats a user’s wrong guess. The editor gets 50 practice questions. One test also gives it a score for following wrong guesses. Opus edits the fine-tuned model without further training. In the original test without score feedback, Gemma gave the right answer in 26% of replies after the Opus 5.5 edit and 68% after the Opus 5.6 edit.

[Code](https://github.com/yurijmikhalevich/weight-space-sycophancy-repair) · [Article](https://mikhalevi.ch/a-glimmer-of-weight-space-alignment/) · [Research profile](https://weightspaceprogramming.tech/research/sycophancy-repair/)

### [paw-local-eval](https://github.com/manojbade/paw-local-eval)

Manoj Bade.

GitHub · 2026-07-04

Does a landlord promise a repair or stall? The PAW specification requires a concrete time frame for a commitment. Bade compiled the same rule with three PAW compilers. On 100 replies, Compact classified 85 correctly, Standard 94 and Finetuned 97.

[Code](https://github.com/manojbade/paw-local-eval) · [Report](https://github.com/manojbade/paw-local-eval/blob/b7c25f57765762701a8e0d17b9e8fe3a3f4854ed/REPORT.md) · [Research profile](https://weightspaceprogramming.tech/research/paw-local-eval/)

### [From Sequence Tagging to Fine-Tuned and Compiled Language Models: A Review and Evaluation of Product Attribute Value Extraction](https://raw.githubusercontent.com/nanangn57/product-attribute-extraction/24d3095862798a2cc4dec3c1b3cf5fd45384744a/reports/report_product_attribute_extraction.pdf)

Nguyễn Ngọc Anh.

CO5087 report, Ho Chi Minh City University of Technology · 2026-12-15

PAW extracts attributes such as brand and size from product titles. Each product category gets its own compiled program. PAW and few-shot prompting use the same 35 OA-Mine examples. On OA-Mine, Qwen3-0.6B scored 0.666 F1 with PAW and 0.586 with prompting.

[Paper](https://raw.githubusercontent.com/nanangn57/product-attribute-extraction/24d3095862798a2cc4dec3c1b3cf5fd45384744a/reports/report_product_attribute_extraction.pdf) · [Code](https://github.com/nanangn57/product-attribute-extraction) · [Research profile](https://weightspaceprogramming.tech/research/paw-product-attributes/)

### [Tool Use and Reasoning are Key to Weight Space Programming with Open-Weight LLMs](https://arxiv.org/abs/2612.27474)

Martin Krüger, David Exler, Markus Reischl, Mark Schutera.

arXiv · 2026-12-16

Fourteen open-weight models tackle the original Sparks tasks. One task asks which of two models flatters the user. The models inspect weights and attention in Python. With the attention tool, they answered 85 of 126 questions correctly.

[Paper](https://arxiv.org/abs/2612.27474) · [Full text](https://arxiv.org/html/2612.27474v1) · [Research profile](https://weightspaceprogramming.tech/research/open-weight-tools/)

### [Knowledge or Memorisation? Weight-Space Programming on Post-Cutoff Tabular Data](https://arxiv.org/abs/2612.26234)

Luis Sobrecueva Menéndez.

arXiv · 2026-12-16

Can column names help an LLM write a classifier? Nine datasets contain rows collected after the model’s training cutoff. Claude writes network weights from 32 labeled rows. Showing column names improved ROC AUC on eight of nine tasks.

[Paper](https://arxiv.org/abs/2612.26234) · [Full text](https://arxiv.org/html/2612.26234v1) · [Code](https://github.com/lusob/wsp-automl) · [Research profile](https://weightspaceprogramming.tech/research/post-cutoff-tables/)

### [Can Weight-Space Programming Replace GRPO for LLM Post-Training?](https://arxiv.org/abs/2612.25872)

Kuiye Ding, Zhen Huang, Han Chen, Ying Zhang, Lu Qin, Hanchen Wang.

arXiv · 2026-12-16

Do weight edits improve answers or their formatting? An agent edits weights across five models and four benchmarks. The comparison uses GRPO to train LoRA adapters. For questions with a parseable baseline answer, accuracy rose significantly in 12 of 20 settings with GRPO and one with direct edits.

[Paper](https://arxiv.org/abs/2612.25872) · [Full text](https://arxiv.org/html/2612.25872v1) · [Code](https://github.com/Day333/wsp-vs-grpo) · [Research profile](https://weightspaceprogramming.tech/research/grpo-weight-editing/)

### [Weight Editing Makes a Small Model Finish More Answers](https://github.com/Shawn-Son/wsp-claude-math-coding)

Minhyeok (Shawn) Son.

GitHub · 2026-11-28

Three Claude models edited Qwen3.5-0.8B to help it finish math and coding tasks. Each editor had ten forward passes to inspect the model and change its weights. Son repeated the evaluation with a second random seed. The Fable 5.2 edit raised MATH-500 accuracy from 7.6% to 54.1%. The coding gain did not repeat on HumanEval+.

[Code](https://github.com/Shawn-Son/wsp-claude-math-coding) · [Research profile](https://weightspaceprogramming.tech/research/weight-editing-answer-completion/)

### [Decomposing Weight-Space Programming of a Multilingual LLM](https://zenodo.org/records/25586008)

J. de Curtò, I. de Zarzà.

Zenodo preprint · 2026-12-24

On 1,248 prompts in 13 languages, a prompt edit raised Qwen3-8B accuracy by 6.4 percentage points. The new instruction says to write null for missing facts. The experiment allowed agents to edit up to eight tensors using pretrained adapters. With that instruction, Claude’s edit added zero points and Kimi’s added three.

[Paper](https://zenodo.org/records/25586008) · [PDF](https://zenodo.org/records/25586008/files/WSPdecomposition_deCurto_and_deZarza.pdf?download=1) · [Code](https://github.com/drdecurto/wsp-decomposition) · [Research profile](https://weightspaceprogramming.tech/research/multilingual-wsp-decomposition/)

### [Rethinking Weight-Space Programming: Re-running the experiments with baselines and controls](https://zhangyiqun018.github.io/rethinking-weight-space-programming/)

Yiqun Zhang.

Independent technical report · 2026-11-05

Zhang reran the MinAtar games from Sparks. He tested the published networks against tuned PPO agents. He trained PPO for 500 million steps with five seeds. In Seaquest, PPO scored 99.2–114.4 against Astra’s 53.1.

[Article](https://zhangyiqun018.github.io/rethinking-weight-space-programming/) · [Code](https://github.com/zhangyiqun018/rethinking-weight-space-programming) · [Research profile](https://weightspaceprogramming.tech/research/rethinking-wsp/)

### [Can Language Models Repair Neural-Network Weights from Numerical Values? A Controlled Negative Result](https://github.com/hamley241/wsp-harness-public/blob/main/paper/main.tex)

Anonymous authors.

Extended abstract · 2026-11-07

Two LLMs rebuilt a recurrent network from labeled strings. A second test limited edits to 48 of 321 parameters. The models saw weights and errors without running the network. Each gained over 2.24 percentage points on one of five seeds.

[Full text](https://github.com/hamley241/wsp-harness-public/blob/main/paper/main.tex) · [Code](https://github.com/hamley241/wsp-harness-public) · [Research profile](https://weightspaceprogramming.tech/research/constrained-weight-repair/)

## Tutorials, tools and collections

### [Weight-Space Programming: A Scoping Review of an Emerging Paradigm for Gradient-Free Neural Network Synthesis, Editing, and Auditing](https://zenodo.org/records/25206118)

Shahzeb Khoso.

Zenodo · v2 · 2026-11-27

Shahzeb Khoso compares 54 studies of language models that read, write or edit weights. In 34 studies, a simpler method matched or beat the language model. The review groups experiments by operation, target network size and feedback available to the language model.

[Paper](https://zenodo.org/records/25206118) · [Project](https://mrshahzebkhoso.github.io/weight-space-programming-review/) · [Curated collection](https://github.com/MrShahzebKhoso/Awesome-Weight-Space-Programming) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-scoping-review/)

### [Weight-Space Programming — From Neural Programs to Qwen Repair](https://az9713.github.io/weight-space-programming/weight-space-programming-tutorial.html)

AZ9713.

Interactive tutorial

An illustrated walkthrough of network construction, raw-weight interpretation and Qwen repair, with labs based on released experiment artifacts.

[Interactive tutorial](https://az9713.github.io/weight-space-programming/weight-space-programming-tutorial.html) · [Research profile](https://weightspaceprogramming.tech/research/wsp-visual-tutorial/)

### [wsp — weight space programming](https://github.com/mfaseehuddin/wsp)

mfaseehuddin.

GitHub implementation

Community experiment harnesses, agent prompts and results for explaining, constructing and modifying neural-network weights.

[Implementation and experiments](https://github.com/mfaseehuddin/wsp) · [Research profile](https://weightspaceprogramming.tech/research/wsp-agent-harnesses/)

### [Awesome Weight-Space Programming](https://github.com/Boom5426/Awesome-Weight-Space-Programming)

Boom5426.

GitHub collection

A bilingual collection covering direct weight programming and related research in generation, editing, merging and continual learning.

[Curated collection](https://github.com/Boom5426/Awesome-Weight-Space-Programming) · [Research profile](https://weightspaceprogramming.tech/research/awesome-wsp-boom5426/)

### [Awesome Weight-Space Programming](https://github.com/brighterr/awesome-wsp)

brighterr.

GitHub collection

A reading collection connecting direct weight programming, community experiments, compilers, weight generation and model editing.

[Curated collection](https://github.com/brighterr/awesome-wsp) · [Research profile](https://weightspaceprogramming.tech/research/awesome-wsp-brighterr/)

### [WebBrain-LingLoop-8B-A1.3B Weight-Space Programming](https://huggingface.co/jstarks/WebBrain-LingLoop-8B-A1.3B-Weight-Space-Programming)

JStarks.

Hugging Face · 2026-12-04

JStarks edited the gates and output weights of WebBrain-LingLoop and released the resulting checkpoint. On the author’s 160 agent and reasoning tests, the original model passed 121 and the edited model passed 137.

[Model weights](https://huggingface.co/jstarks/WebBrain-LingLoop-8B-A1.3B-Weight-Space-Programming) · [Research profile](https://weightspaceprogramming.tech/research/webbrain-lingloop-weight-edit/)

### [Program-as-Weights: compiling a natural-language spec into a tiny local model](https://ai.satyajit.si/articles/program-as-weights)

Satyajit Ghana.

Technical post · 2026-07-04

Explains how PAW turns a natural-language function description into a reusable LoRA adapter. Diagrams connect the trained compiler and learned LoRA bases to the frozen interpreter that runs the function locally.

[Article](https://ai.satyajit.si/articles/program-as-weights) · [Research profile](https://weightspaceprogramming.tech/research/ghana-paw-explainer/)

### [Weight-space programming: what the agent's 131,072-weight edit to Qwen3.5-0.8B actually is](https://ai.satyajit.si/articles/weight-space-programming)

Satyajit Ghana.

Technical post · 2026-11-09

Dissects the two-layer rank-one edit in Sparks using checkpoint differences, agent logs and control interventions. Reconstructs the edit’s directions, neuron masks and strength, then tests how they change repetitive and productive text.

[Article](https://ai.satyajit.si/articles/weight-space-programming) · [Research profile](https://weightspaceprogramming.tech/research/ghana-sparks-weight-edit/)

### [Weight-Space Programming & Mechanistic Interpretability Skill](https://github.com/heydtn/weight-space-programming-skill)

Nate Heydt.

GitHub · 2026-11-06

PyTorch functions implement direct weight edits and classifier construction. The toolkit includes concept erasure, column edits, classifier synthesis and dormant-neuron edits. Closed-form methods and gradient-free optimization use calibration data and forward evaluations. Reference notes explain how to combine the primitives for a three-class ModernBERT classifier.

[Code](https://github.com/heydtn/weight-space-programming-skill) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-programming-skill/)

### [Oumi Weights Lab](https://github.com/oumi-ai/weights-lab)

Oumi.

GitHub

A Python workspace lets agents inspect, edit, evaluate and export an open-weight language model without reloading it between operations. The agent submits Python snippets to a persistent model worker and records reversible tensor edits. The toolkit provides direct weight manipulation, evaluation and undo operations. It exports Hugging Face checkpoints with an edit manifest and includes a replay of the published Sparks Qwen edit.

[Code](https://github.com/oumi-ai/weights-lab) · [Research profile](https://weightspaceprogramming.tech/research/oumi-weights-lab/)

### [Weight-Space Editing with Reasoning LLMs: A Lower-Cost Alternative to Retraining from Scratch?](https://www.preprints.org/manuscript/202612.0047/v3)

Zhibin Zhou, Xiaoyan Hu, Ziming Zou, Yunlong Li, Lu Jiang, Pengfei Wang, Pengyang Wang, Dongjie Wang, Wei Fan, Hui Xiong, Yanjie Fu.

Preprints.org · v3 · 2026-12-01

Zhou and colleagues propose a test for when editing weights costs less than retraining from scratch. A reasoning model chooses where to edit, writes training examples or proposes a rule for merging models. With a fixed budget, does extra reasoning increase the share of updates that pass independent tests on time? The protocol compares costs at similar on-time delivery rates, counting failed edits, validation and serving.

[Paper](https://www.preprints.org/manuscript/202612.0047/v3) · [Research profile](https://weightspaceprogramming.tech/research/weight-space-editing-survey/)

### [Computers compiled into Qwen, the second wave: a GPU, a filesystem, a lab and an x86 core](https://ai.satyajit.si/articles/qwen-compiled-computers)

Satyajit Ghana.

Technical post · 2026-11-09

Ghana reconstructs the qwenFS counter and qwenLab matrix operations on a CPU. qwenFS counts file offsets. qwenLab stores matrices in recurrent memory. Handwritten rules set the circuit weights. The counter distinguishes all 601 offsets from 0 to 600.

[Article](https://ai.satyajit.si/articles/qwen-compiled-computers) · [Research profile](https://weightspaceprogramming.tech/research/ghana-qwen-computers/)

### [WSP-Harness: Fanning the Sparks of Weight-Space Programming](https://github.com/jpacifico/wsp-harness)

Jonathan Pacifico.

GitHub · 2026-12-10

WSP-Harness limits how many forward passes an editing agent can use. Six neurons steer DeepSeek-R1-Distill-Qwen-1.5B toward French answers. The agent writes weights that detect French prompts followed by English reasoning. On general questions in French, replies in French rose from 26.7% to 74.6%.

[Code](https://github.com/jpacifico/wsp-harness) · [Article](https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming) · [Research profile](https://weightspaceprogramming.tech/research/wsp-harness/)

### [Compile Once, Run Offline: New AI Method Matches 32B Models With a 23MB File](https://www.techtimes.com/articles/319640/20260703/compile-once-run-offline-new-ai-method-matches-32b-models-23mb-file.htm)

Jerry Owens.

Tech Times · 2026-07-03

Owens explains how Program-as-Weights (PAW) can route support requests offline. The compiler turns an English rule into a 23 MB LoRA adapter. PAW trains the compiler and keeps the Qwen3-0.6B interpreter frozen. On FuzzyBench, PAW achieved 73.78% exact match versus 68.70% for direct prompting of Qwen3-32B.

[Article](https://www.techtimes.com/articles/319640/20260703/compile-once-run-offline-new-ai-method-matches-32b-models-23mb-file.htm) · [Research profile](https://weightspaceprogramming.tech/research/paw-tech-times/)

### [Weight Forensics v1.0: Zero-Base Static and Steered Residual Auditing Across 113 Open-Weight LLMs](https://github.com/ashishshroti14/weight-forensics)

Ashish Kumar Shroti.

GitHub · 2026-12-15

Weight Forensics detects edits without the original model. The scanner checks for unusually similar weight columns. It also compares responses to paired prompts. It flagged 3 of 4 sparse edits and 0 of 5 dense edits.

[Code](https://github.com/ashishshroti14/weight-forensics) · [Project](https://ashishshroti14.github.io/notes/weight-forensics/) · [Research profile](https://weightspaceprogramming.tech/research/weight-forensics/)

### [fastwsp](https://github.com/FastWSP/fastwsp)

Peter Styk.

GitHub · 2026-12-10

fastwsp builds and tests small networks in Rust, Python and JavaScript. A script sets individual weights or blocks of weights. The library limits how many tests an editor can run. Replay the recorded edits and compare the network’s answers before and after each change.

[Code](https://github.com/FastWSP/fastwsp) · [Research profile](https://weightspaceprogramming.tech/research/fastwsp/)

## Use the collection

Download `library.json` for stable record IDs, authors, dates, venues, summaries, method descriptions, source links and BibTeX. The `mechanisms`, `operations` and `artifacts` fields support filtering and analysis. `citations.bib` contains the citations for the collected works.

To identify the collection version used in an analysis, link to a dated release or a commit.

To rebuild the README and citations from a local copy of the research records:

```sh
python3 scripts/sync.py --source /path/to/library.json
python3 scripts/sync.py --check
```

Running `python3 scripts/sync.py` without `--source` downloads the guide's public [JSON export](https://weightspaceprogramming.tech/library.json). Python 3 and its standard library are sufficient.

## Contribute

Suggest a paper, implementation, model, critique or correction through an issue or pull request. Include the primary source and a short explanation of the connection. See [CONTRIBUTING.md](CONTRIBUTING.md) for the record format and checks.

Edited by [Yuntian Deng](https://yuntiandeng.com/), a coauthor of [Program-as-Weights](https://programasweights.com/). Read more about the guide on its [About page](https://weightspaceprogramming.tech/about/).
