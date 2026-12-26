<img src="./assets/network.svg" width="100%" alt="Pratik Aher · AI and Data Science · A neural network with two inputs, five hidden units and one output" />

<p align="center">
  <a href="#neural-network-lab">Lab</a> ·
  <a href="#selected-projects">Projects</a> ·
  <a href="#technical-skills">Skills</a> ·
  <a href="https://github.com/pratik-aher-01?tab=repositories">Repos</a>
</p>

I’m **Pratik**, an AI & Data Science student in Maharashtra, India. I’m learning how neural networks turn inputs into predictions, from two bits in a toy problem to body landmarks in a video frame.

**Open to remote AI engineering internships**<br>
[Start a public conversation](https://github.com/pratik-aher-01/pratik-aher-01/issues/new?title=Collaboration%20idea)

## Neural network lab

**Can five hidden neurons learn XOR?** The output should be 1 when the two inputs differ and 0 when they match. A single straight line can’t separate the opposite corners. The network in the banner uses five hidden units with a tanh activation to bend the boundary.

<img src="./assets/xor.png" width="100%" alt="XOR training at steps 0, 100 and 500. The decision boundary separates both orange ones from both teal zeros by step 100. Training loss falls from 0.694 to 0.009." />

Each dot shows the correct answer. The white line is where the model gives each class a 50% chance. **By step 100, all four training examples are correct.** The loss keeps falling as the predictions become more confident.

[Read the NumPy implementation](./experiments/xor.py) · [Browse my ML notebooks](https://github.com/pratik-aher-01/ML/tree/main/notebooks)

<details>
<summary>Run the experiment locally</summary>

From the root of this repository, run the following in a Python environment.

```bash
python -m pip install numpy matplotlib
python experiments/xor.py --plot
```

The script uses a fixed seed, full-batch gradient descent and binary cross-entropy. It prints the predictions and regenerates the chart in `assets/xor.png`. Try changing the learning rate to see how quickly the boundary moves.

</details>

## Selected projects

<a href="https://github.com/pratik-aher-01/AKIRA-Study-Assistant"><img src="./assets/work-1.svg" width="100%" alt="Akira · AI study assistant" /></a>

Akira answers questions about lecture notes, PDFs and slides. I built a retrieval pipeline with **FastAPI and ChromaDB** that checks how well the passages match the question. If the match is weak, Akira searches the web and identifies the source it used.

[Akira repository](https://github.com/pratik-aher-01/AKIRA-Study-Assistant) · [See how Akira selects a source →](https://github.com/pratik-aher-01/AKIRA-Study-Assistant/blob/main/backend/app/core/rag.py)

<a href="https://github.com/pratik-aher-01/Eagle-Eye"><img src="./assets/work-2.svg" width="100%" alt="Eagle Eye · Computer vision" /></a>

I used **YOLO and OpenCV** to track body landmarks in live video. The prototype flags sudden movements and changes in the distance between people for a human reviewer.

[Eagle Eye repository](https://github.com/pratik-aher-01/Eagle-Eye) · [Explore the pose estimator →](https://github.com/pratik-aher-01/Eagle-Eye/blob/main/backend/core/pose_estimator.py)

<a href="https://github.com/pratik-aher-01/labchess"><img src="./assets/work-3.svg" width="100%" alt="LabChess · Multiplayer chess" /></a>

I built live multiplayer chess with **Firebase** and added **Stockfish** for solo practice. After finding that spectators could end a match, I fixed the permissions so only the players could do it.

[LabChess repository](https://github.com/pratik-aher-01/labchess) · [Review the security tests →](https://github.com/pratik-aher-01/labchess/blob/main/test/security_rules.test.js)

## Technical skills

**Machine learning & vision**

<p>
  <img src="./assets/skills/python.svg" width="132" alt="Python" />
  <img src="./assets/skills/pytorch.svg" width="132" alt="PyTorch" />
  <img src="./assets/skills/scikitlearn.svg" width="132" alt="scikit-learn" />
  <img src="./assets/skills/opencv.svg" width="132" alt="OpenCV" />
</p>

**Backend & data**

<p>
  <img src="./assets/skills/fastapi.svg" width="132" alt="FastAPI" />
  <img src="./assets/skills/sqlite.svg" width="132" alt="SQLite" />
  <img src="./assets/skills/firebase.svg" width="132" alt="Firebase" />
  <img src="./assets/skills/docker.svg" width="132" alt="Docker" />
</p>

**Web development**

<p>
  <img src="./assets/skills/javascript.svg" width="132" alt="JavaScript" />
  <img src="./assets/skills/typescript.svg" width="132" alt="TypeScript" />
  <img src="./assets/skills/react.svg" width="132" alt="React" />
  <img src="./assets/skills/nextjs.svg" width="132" alt="Next.js" />
</p>

## What I’m exploring next

**When does a smaller model actually save time?**

I’m testing whether a lightweight classifier can choose between local and cloud models. My plan is to give both routes the same tasks and compare cost, response time and retries. I also want to measure how long people spend correcting each answer. A faster reply can still mean more work.

<details>
<summary>Contribution skyline · 26 weeks</summary>

<img src="./assets/skyline.svg" width="100%" alt="Weekly GitHub activity. Each tower represents a week and each lit floor represents one active day." />

<sub>One tower per week. Each lit floor marks a day with contributions.</sub>

</details>
