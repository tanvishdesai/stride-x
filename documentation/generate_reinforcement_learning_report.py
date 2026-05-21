from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt


BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "Types_of_Machine_Learning_Report.docx"
OUTPUT_PATH = BASE_DIR / "Reinforcement_Learning_Report.docx"


def clear_document_body(doc: Document) -> None:
    body = doc._element.body
    for child in list(body):
        if child.tag.endswith("sectPr"):
            continue
        body.remove(child)


def add_paragraph(
    doc: Document,
    text: str = "",
    *,
    style: str = "Normal",
    alignment=None,
    font_size: int = 12,
    bold: bool = False,
    space_before: int | None = None,
    space_after: int | None = 6,
) -> None:
    paragraph = doc.add_paragraph(style=style)
    if alignment is not None:
        paragraph.alignment = alignment
    if space_before is not None:
        paragraph.paragraph_format.space_before = Pt(space_before)
    if space_after is not None:
        paragraph.paragraph_format.space_after = Pt(space_after)
    run = paragraph.add_run(text)
    run.font.size = Pt(font_size)
    run.bold = bold


content: list[tuple[str, str]] = []


def blank() -> None:
    content.append(("blank", ""))


def chapter(title: str) -> None:
    content.append(("chapter", title))
    blank()


def heading13(title: str, space_before: int = 8) -> None:
    content.append(("heading13", f"{space_before}|{title}"))


def heading14(title: str, space_before: int = 10) -> None:
    content.append(("heading14", f"{space_before}|{title}"))


def paragraph(text: str) -> None:
    content.append(("paragraph", text))


def bullet(text: str) -> None:
    content.append(("bullet", text))


def figure(text: str) -> None:
    content.append(("figure", text))


def centered(text: str) -> None:
    content.append(("centered", text))


chapter("CHAPTER 1: INTRODUCTION")

heading13("1.1 Definition of Reinforcement Learning")
paragraph(
    "Reinforcement Learning (RL) is a branch of machine learning in which an agent learns how "
    "to make decisions by interacting with an environment and observing the consequences of its "
    "actions. Instead of learning from labeled examples, the agent receives evaluative feedback "
    "in the form of rewards and penalties. The objective is not merely to make a single correct "
    "prediction, but to discover a sequence of actions that maximizes cumulative reward over time."
)
paragraph(
    "The core idea behind RL is trial-and-error learning. An agent explores available actions, "
    "experiences their outcomes, and gradually improves its behavior. In formal terms, the agent "
    "learns a policy, which is a mapping from states to actions, so that the expected long-term "
    "return becomes as large as possible. This makes RL especially suitable for tasks where early "
    "decisions influence later opportunities and outcomes."
)
paragraph(
    "Reinforcement learning differs from supervised learning because there is no teacher that "
    "provides the correct answer for every situation. It also differs from unsupervised learning "
    "because the goal is not simply to discover structure in data. RL focuses on decision making "
    "under feedback, where the agent must infer which behaviors are useful from delayed and often "
    "sparse rewards."
)
paragraph(
    "A simple example is a robot learning to navigate a room. At first, it may move randomly and "
    "bump into obstacles. Over repeated interactions, it can learn that certain action sequences "
    "lead to reaching a destination faster or more safely. In the same way, game-playing systems, "
    "recommender engines, autonomous vehicles, and industrial controllers can all be framed as RL "
    "problems when success depends on sequential choices."
)

heading13("1.2 History and Evolution of Reinforcement Learning")
paragraph(
    "The development of reinforcement learning draws from psychology, control theory, operations "
    "research, and artificial intelligence. Its growth has been shaped by several major milestones "
    "that moved the field from theoretical principles to powerful real-world systems."
)
bullet(
    "1950s - Dynamic Programming Foundations: Richard Bellman developed dynamic programming, "
    "introducing recursive optimization ideas that later became central to value functions and "
    "Bellman equations in RL."
)
bullet(
    "1959 - Samuel's Checkers Program: Arthur Samuel built a checkers-playing program that learned "
    "from self-play and experience, demonstrating early forms of adaptive decision making."
)
bullet(
    "1960s to 1970s - Optimal Control and MDPs: Researchers formalized sequential decision making "
    "through Markov decision processes, giving RL a rigorous mathematical foundation."
)
bullet(
    "1983 - Adaptive Heuristic Critic Methods: Andrew Barto, Richard Sutton, and Charles Anderson "
    "demonstrated actor-critic style learning for control tasks such as pole balancing."
)
bullet(
    "1988 to 1989 - Temporal-Difference Learning and Q-Learning: Sutton popularized temporal-"
    "difference methods, and Chris Watkins introduced Q-learning, one of the most influential RL "
    "algorithms ever developed."
)
bullet(
    "1992 - TD-Gammon: Gerald Tesauro's backgammon system showed that reinforcement learning could "
    "produce expert-level strategies through self-play and value approximation."
)
bullet(
    "1998 - Reinforcement Learning Textbook Era: The first edition of Sutton and Barto's "
    "\"Reinforcement Learning: An Introduction\" consolidated the field and helped standardize its "
    "terminology and methods."
)
bullet(
    "2013 to 2015 - Deep Reinforcement Learning Breakthrough: DeepMind combined deep neural "
    "networks with Q-learning to create DQN, which achieved human-level performance on many Atari "
    "games."
)
bullet(
    "2016 - AlphaGo: DeepMind's AlphaGo defeated world champion Lee Sedol by combining deep neural "
    "networks, tree search, and reinforcement learning, marking a historic AI milestone."
)
bullet(
    "2018 to 2019 - Large-Scale Multi-Agent Successes: Systems such as OpenAI Five and AlphaStar "
    "showed that RL could tackle complex, high-dimensional, multiplayer strategy games."
)
bullet(
    "2020s - Real-World and Human-Centered RL: Offline RL, safe RL, robotics applications, and "
    "reinforcement learning from human feedback expanded the field beyond games into practical "
    "products and advanced AI systems."
)
paragraph(
    "This evolution shows how reinforcement learning progressed from a theoretical framework to a "
    "powerful approach for building adaptive systems. Today, RL is an important part of modern AI "
    "research and is increasingly used wherever machines must act, adapt, and optimize over time."
)

heading13("1.3 Importance of Reinforcement Learning in Modern Technology")
paragraph(
    "Reinforcement learning has become increasingly important because many modern technological "
    "systems operate in dynamic environments where decisions must be made continuously rather than "
    "once. RL offers a principled way to learn such behavior directly from interaction."
)
bullet(
    "Sequential Decision Making: RL is designed for problems where the quality of one decision "
    "depends on what happened earlier and what will happen later, such as navigation, robotics, "
    "and resource allocation."
)
bullet(
    "Learning from Consequences: RL does not require fully labeled datasets. This is valuable in "
    "domains where collecting the correct action for every state is impossible or too expensive."
)
bullet(
    "Adaptation in Changing Environments: RL agents can continue improving as conditions change, "
    "making them useful in uncertain, non-stationary, and competitive settings."
)
bullet(
    "Optimization of Long-Term Outcomes: Many systems must trade short-term gains for better "
    "future results. RL naturally models this long-horizon planning problem."
)
bullet(
    "Automation of Complex Control Tasks: RL can discover strategies for decision problems that "
    "are difficult to solve with hand-crafted rules, especially when the environment is too "
    "complex for explicit programming."
)
bullet(
    "Support for Autonomous Systems: From warehouse robots to energy management and intelligent "
    "assistants, RL provides the learning framework needed for greater autonomy."
)

heading13("1.4 Relationship with Machine Learning, Artificial Intelligence, and Control Theory")
paragraph(
    "Reinforcement learning is a major subfield of machine learning and artificial intelligence. "
    "Within machine learning, it stands alongside supervised and unsupervised learning as a "
    "distinct paradigm. Supervised learning focuses on predicting labels, unsupervised learning "
    "focuses on discovering patterns, and reinforcement learning focuses on learning behavior "
    "through interaction and feedback."
)
paragraph(
    "RL is also deeply connected to control theory because both fields study how an agent or "
    "controller should act in a dynamic system to achieve a desired objective. Traditional control "
    "methods usually depend on accurate mathematical models, while RL can often learn effective "
    "behavior directly from experience. Modern deep reinforcement learning further connects RL "
    "with deep learning by using neural networks to represent policies and value functions in "
    "large state spaces."
)

chapter("CHAPTER 2: FUNDAMENTALS OF REINFORCEMENT LEARNING")

heading13("2.1 Agent, Environment, State, Action, and Reward")
paragraph(
    "Every reinforcement learning problem is built around an interaction loop between an agent and "
    "its environment. At each time step, the agent observes the current situation, selects an "
    "action, receives feedback, and transitions to a new state. Understanding these core elements "
    "is essential for understanding how RL systems learn."
)
bullet(
    "Agent: The decision-making entity that learns from experience. It may be a robot, a software "
    "program, a game-playing system, or an automated controller."
)
bullet(
    "Environment: The external system with which the agent interacts. It responds to the agent's "
    "actions by producing new states and rewards."
)
bullet(
    "State: A representation of the current condition of the environment as perceived by the "
    "agent. Good state design captures the information needed for decision making."
)
bullet(
    "Action: A choice available to the agent in a given state. Actions may be discrete, such as "
    "move left or right, or continuous, such as steering angles or motor torques."
)
bullet(
    "Reward: A scalar feedback signal that indicates the immediate desirability of an outcome. "
    "Positive rewards reinforce useful behavior, while negative rewards discourage harmful actions."
)
paragraph(
    "These components together define the agent-environment interaction loop. Over repeated "
    "episodes or continuous operation, the agent accumulates experience and improves its policy. "
    "The difficulty of RL lies in the fact that the best action often depends on long-term "
    "consequences rather than immediate reward alone."
)
figure("[Figure 1: Reinforcement Learning Agent-Environment Interaction Loop]")

heading13("2.2 Policy, Episode, Return, and Value Function")
paragraph(
    "Beyond the basic components, reinforcement learning relies on several conceptual tools that "
    "allow the agent to reason about behavior and long-term performance."
)
bullet(
    "Policy: The agent's strategy for selecting actions. A policy may be deterministic, where one "
    "state maps to one action, or stochastic, where the policy outputs a probability distribution "
    "over actions."
)
bullet(
    "Episode: A sequence of interactions from an initial state to a terminal state. Many RL tasks "
    "such as games and simulated missions are naturally episodic."
)
bullet(
    "Return: The total cumulative reward collected over time. RL typically uses discounted return, "
    "where future rewards are multiplied by powers of gamma so that immediate and future outcomes "
    "can be balanced."
)
bullet(
    "State-Value Function V(s): The expected return when the agent starts in state s and follows a "
    "particular policy afterward."
)
bullet(
    "Action-Value Function Q(s, a): The expected return when the agent takes action a in state s "
    "and then follows a policy afterward."
)
paragraph(
    "Value functions are crucial because they estimate how promising a state or action is in terms "
    "of future reward. Many RL algorithms learn these estimates directly, while others use them to "
    "improve a policy. The idea of return also shows why RL is different from myopic decision "
    "making: a good action is one that supports long-term success, not simply short-term gain."
)

heading13("2.3 Exploration vs Exploitation")
paragraph(
    "One of the central challenges in reinforcement learning is the exploration-exploitation "
    "tradeoff. The agent must decide whether to exploit actions that currently appear best or to "
    "explore alternative actions that may lead to even better outcomes in the future."
)
bullet(
    "Exploitation: Choosing the action that currently seems most valuable based on what the agent "
    "has already learned."
)
bullet(
    "Exploration: Trying actions whose consequences are uncertain in order to gather new "
    "information and avoid settling too early on a suboptimal strategy."
)
paragraph(
    "A purely exploitative agent can get trapped in mediocre behavior because it never discovers "
    "better alternatives. A purely exploratory agent wastes time and may never stabilize. Practical "
    "RL algorithms manage this balance using methods such as epsilon-greedy action selection, "
    "entropy regularization, upper-confidence strategies, curiosity-driven rewards, or scheduled "
    "exploration policies."
)

heading13("2.4 Markov Decision Processes and Bellman Equations")
paragraph(
    "Most reinforcement learning problems are modeled as Markov decision processes (MDPs). An MDP "
    "provides the mathematical framework for describing sequential decision making under "
    "uncertainty."
)
bullet("States S: The set of possible situations the agent may encounter.")
bullet("Actions A: The set of possible choices available to the agent.")
bullet(
    "Transition Function P: The probability of moving to a new state after taking a particular "
    "action in the current state."
)
bullet(
    "Reward Function R: The immediate scalar reward associated with a state transition or state-"
    "action pair."
)
bullet(
    "Discount Factor gamma: A parameter between 0 and 1 that determines how much future rewards "
    "matter relative to immediate rewards."
)
paragraph(
    "The Markov property means that the future depends only on the present state and action, not "
    "on the full history. Bellman equations express the recursive nature of optimal decision "
    "making by stating that the value of a state equals the immediate reward plus the value of the "
    "next state. In simple form, the optimal value can be described as the best expected choice of "
    "reward plus gamma times the value of the next state. These equations form the foundation of "
    "dynamic programming, temporal-difference learning, and many deep RL methods."
)

chapter("CHAPTER 3: TYPES OF REINFORCEMENT LEARNING")

paragraph(
    "Reinforcement learning can be categorized into several major approaches depending on how the "
    "agent represents experience, whether it learns a model of the environment, and whether it "
    "optimizes value functions, policies, or both. The following categories capture the most "
    "widely used families of RL methods in modern practice."
)
figure("[Figure 2: Types of Reinforcement Learning - Taxonomy Diagram]")

heading14("3.1 Model-Based Reinforcement Learning")
heading13("3.1.1 Definition and Working Mechanism", space_before=6)
paragraph(
    "Model-based reinforcement learning uses an explicit model of the environment's dynamics. This "
    "model may be known in advance or learned from interaction data. Once the agent has a model, "
    "it can simulate possible futures, evaluate candidate actions, and plan behavior before acting "
    "in the real environment."
)
paragraph(
    "The major advantage of model-based RL is that it can be sample efficient. Because the agent "
    "can reason with a model, it often needs fewer real-world interactions than methods that learn "
    "only from raw trial and error. This is particularly attractive in domains where data "
    "collection is costly, risky, or slow, such as robotics and industrial control."
)
figure("[Figure 3: Model-Based Reinforcement Learning Planning Diagram]")

heading13("3.1.2 Core Process", space_before=6)
paragraph("A typical model-based RL pipeline involves the following stages:")
bullet(
    "Model Learning: Estimate transition and reward dynamics from observations if the environment "
    "model is not already available."
)
bullet(
    "Planning: Use the model to simulate trajectories, evaluate action sequences, or search ahead "
    "before taking a real action."
)
bullet(
    "Policy Improvement: Update the policy based on the plans or simulated experience generated by "
    "the model."
)
bullet(
    "Model Refinement: Continuously improve the model as more interaction data becomes available."
)

heading13("3.1.3 Key Algorithms", space_before=6)
bullet(
    "Dynamic Programming: Classical planning methods such as value iteration and policy iteration "
    "assume a known model and compute optimal policies by repeated Bellman updates."
)
bullet(
    "Dyna-Q: Combines real experience with simulated planning updates from a learned model, "
    "bridging model-free and model-based learning."
)
bullet(
    "Model Predictive Control (MPC): Repeatedly plans over a short horizon using a model and "
    "executes only the first action before re-planning."
)
bullet(
    "Monte Carlo Tree Search (MCTS): Explores future action sequences in a search tree and has "
    "been highly successful in games such as Go when combined with learned policies and values."
)
bullet(
    "MuZero: Learns internal dynamics useful for planning without requiring a hand-crafted model of "
    "the full environment state."
)

heading13("3.1.4 Real-World Examples", space_before=6)
bullet(
    "Robotics: Planning with learned dynamics helps robots manipulate objects and move more safely "
    "with fewer costly real-world trials."
)
bullet(
    "Autonomous Driving: World models and predictive control are used for trajectory planning, lane "
    "selection, and decision making under traffic uncertainty."
)
bullet(
    "Game Playing: Search-based systems such as AlphaGo and MuZero use model-based ideas to plan "
    "ahead rather than choosing actions purely reactively."
)
bullet(
    "Industrial Process Control: Factories and power systems use predictive models to optimize "
    "process variables while respecting operational constraints."
)

heading13("3.1.5 Advantages and Limitations", space_before=6)
paragraph("Advantages:")
bullet(
    "Often requires fewer real interactions because the agent can learn from simulated rollouts."
)
bullet("Supports planning and look-ahead reasoning in uncertain environments.")
bullet(
    "Can improve safety by evaluating candidate actions in a model before execution."
)
bullet(
    "Useful when the environment has known structure or can be modeled with reasonable accuracy."
)
paragraph("Limitations:")
bullet(
    "Learning an accurate model can be difficult in high-dimensional, noisy, or partially observed "
    "environments."
)
bullet(
    "Model errors can accumulate and lead to poor planning decisions, a problem often called model "
    "bias."
)
bullet(
    "Planning can be computationally expensive, especially in large action spaces or long horizons."
)
bullet(
    "The approach may become impractical when the real-world environment changes faster than the "
    "model can adapt."
)

blank()
heading14("3.2 Value-Based Reinforcement Learning")
heading13("3.2.1 Definition and Working Mechanism", space_before=6)
paragraph(
    "Value-based reinforcement learning focuses on learning how good it is to be in a state or to "
    "take a specific action in a state. Instead of directly learning a policy, the agent learns a "
    "value function and then chooses the action with the highest estimated value."
)
paragraph(
    "This approach is especially effective when the action space is discrete. The agent repeatedly "
    "updates value estimates using observed rewards and transitions. Over time, accurate values "
    "allow the agent to behave optimally by selecting actions that maximize expected return."
)
figure("[Figure 4: Value-Based Reinforcement Learning Workflow]")

heading13("3.2.2 Learning Mechanism", space_before=6)
bullet(
    "Bootstrapping: Value estimates are updated using other learned estimates, enabling efficient "
    "incremental learning from partial experience."
)
bullet(
    "Temporal-Difference Updates: The agent corrects its value predictions by comparing expected "
    "and observed outcomes after each transition."
)
bullet(
    "Action Selection: Exploration strategies such as epsilon-greedy help the agent avoid "
    "premature convergence to weak policies."
)
bullet(
    "Off-Policy Learning: Some methods learn the value of an optimal policy even while following a "
    "different exploratory behavior policy."
)

heading13("3.2.3 Key Algorithms", space_before=6)
bullet(
    "SARSA: An on-policy temporal-difference algorithm that updates values using the action "
    "actually chosen by the current policy."
)
bullet(
    "Q-Learning: A classic off-policy algorithm that learns optimal action values by bootstrapping "
    "toward the best estimated next action."
)
bullet(
    "Deep Q-Network (DQN): Uses a neural network to approximate Q-values for high-dimensional "
    "inputs such as images, enabling breakthrough Atari results."
)
bullet(
    "Double DQN: Reduces Q-value overestimation by separating action selection from action "
    "evaluation during target computation."
)
bullet(
    "Dueling DQN and Prioritized Replay Extensions: Improve sample usage and value representation "
    "for more stable deep value learning."
)
figure("[Figure 5: Q-Learning and Deep Q-Network Decision Process]")

heading13("3.2.4 Applications", space_before=6)
bullet(
    "Game Playing: Value-based methods have been widely used for arcade games, board-game "
    "subtasks, and digital control benchmarks."
)
bullet(
    "Traffic Signal Control: Agents learn signal timing policies that reduce congestion and waiting "
    "time in road networks."
)
bullet(
    "Resource Allocation: Value-based RL can optimize scheduling, queue management, and server "
    "assignment when decisions are discrete."
)
bullet(
    "Network Routing: Systems can learn packet forwarding or channel selection decisions based on "
    "long-term performance metrics."
)
bullet(
    "Recommendation and Ranking: RL can choose which content to show next in order to optimize "
    "engagement over a session rather than one isolated click."
)

heading13("3.2.5 Advantages and Limitations", space_before=6)
paragraph("Advantages:")
bullet("Conceptually simple and well understood, especially in tabular settings.")
bullet("Works well for many discrete-action problems and benchmark environments.")
bullet(
    "Can reuse experience efficiently through replay buffers and off-policy learning in deep RL."
)
bullet(
    "Provides explicit action-value estimates that help analyze why the agent prefers certain "
    "actions."
)
paragraph("Limitations:")
bullet("Less natural for continuous action spaces where exhaustive action comparison is difficult.")
bullet(
    "Can become unstable when combined with function approximation, delayed rewards, and poor "
    "exploration."
)
bullet(
    "Sparse-reward tasks often make value estimation slow because useful feedback arrives only "
    "rarely."
)
bullet(
    "Overestimation and distribution shift can degrade performance if targets are not controlled "
    "carefully."
)

blank()
heading14("3.3 Policy-Based Reinforcement Learning")
heading13("3.3.1 Concept and Need", space_before=6)
paragraph(
    "Policy-based reinforcement learning directly learns the policy itself rather than first "
    "learning a value table for every action. The policy is typically represented by a "
    "parameterized function, often a neural network, that outputs either a probability "
    "distribution over actions or the exact continuous control values to execute."
)
paragraph(
    "This approach is especially important when the action space is continuous or when a "
    "stochastic policy is desirable. In robotics, locomotion, and complex control problems, "
    "directly optimizing the policy can be more natural than searching over action values."
)
paragraph(
    "Policy-based methods aim to maximize expected return by adjusting policy parameters in the "
    "direction that makes rewarding trajectories more likely. This is often achieved using policy "
    "gradient methods, where the gradient of expected return with respect to policy parameters is "
    "estimated from sampled experience."
)
figure("[Figure 6: Policy Gradient Learning Framework]")

heading13("3.3.2 Working Mechanism", space_before=6)
paragraph("Common steps in policy-based learning include:")
bullet(
    "Policy Parameterization: Represent the agent's behavior with parameters such as neural network "
    "weights."
)
bullet(
    "Trajectory Sampling: Run the current policy in the environment to collect state, action, and "
    "reward sequences."
)
bullet(
    "Return or Advantage Estimation: Compute how favorable the sampled actions were relative to "
    "expected behavior."
)
bullet(
    "Gradient Update: Adjust policy parameters to increase the probability of actions that led to "
    "better outcomes."
)
bullet(
    "Regularization and Stabilization: Use methods such as entropy bonuses, baselines, clipping, "
    "or trust regions to reduce variance and prevent unstable updates."
)

heading13("3.3.3 Real-World Use Cases", space_before=6)
bullet(
    "Robot Locomotion: Policy gradients are widely used for walking, running, and manipulation in "
    "continuous control environments."
)
bullet(
    "Autonomous Flight and Control: Drones and other vehicles can learn smooth control signals "
    "through direct policy optimization."
)
bullet(
    "Dialogue Systems: Policies can be trained to choose conversational actions that improve long-"
    "term user satisfaction."
)
bullet(
    "Personalization Systems: Policy methods can optimize sequences of recommendations or "
    "interventions based on user responses over time."
)
bullet(
    "Simulation-Based Strategy Learning: Policy-based RL is often used when complex environments "
    "make explicit value estimation difficult."
)

blank()
heading14("3.4 Actor-Critic Reinforcement Learning")
heading13("3.4.1 Definition and Core Components", space_before=6)
paragraph(
    "Actor-critic methods combine the strengths of value-based and policy-based reinforcement "
    "learning. The actor is responsible for selecting actions, while the critic estimates how good "
    "those actions or states are. By learning both together, the actor can receive a more informed "
    "training signal than raw rewards alone."
)
paragraph(
    "This family of methods has become one of the most practical and widely used approaches in "
    "modern deep reinforcement learning because it supports continuous control, scales well with "
    "neural networks, and often achieves a strong balance between stability and performance."
)
bullet(
    "Actor: The policy component that outputs an action or action distribution for the current "
    "state."
)
bullet(
    "Critic: The value-estimation component that judges states, actions, or advantages to guide "
    "policy improvement."
)
bullet(
    "Advantage Signal: A measure of whether an action performed better or worse than expected, "
    "used to sharpen policy updates."
)
bullet(
    "Shared Representation: In deep RL, actor and critic may share early neural network layers and "
    "then split into separate heads."
)
bullet(
    "On-Policy and Off-Policy Variants: Actor-critic methods span both families, from A2C and PPO "
    "to DDPG, TD3, and SAC."
)
figure("[Figure 7: Actor-Critic Architecture Diagram]")

heading13("3.4.2 Working Process", space_before=6)
paragraph(
    "In actor-critic learning, the agent interacts with the environment and stores the resulting "
    "transitions. The critic evaluates how promising the experienced states or actions were, and "
    "the actor updates the policy in the direction favored by the critic's feedback. The overall "
    "process can be summarized as follows:"
)
bullet("Observe the current state and sample an action from the actor.")
bullet("Execute the action in the environment and receive reward and next state.")
bullet("Update the critic using temporal-difference error or another value-learning target.")
bullet("Compute an advantage or policy gradient signal from the critic's estimate.")
bullet("Adjust the actor to favor actions that yielded better-than-expected outcomes.")

heading13("3.4.3 Applications", space_before=6)
bullet(
    "Robotics: Actor-critic methods are widely used for manipulation, locomotion, and dexterous "
    "control because they handle continuous actions effectively."
)
bullet(
    "Autonomous Driving and Mobility: They support lane keeping, steering, speed control, and "
    "decision making in simulated traffic environments."
)
bullet(
    "Data Center and Energy Optimization: Actor-critic agents can continuously regulate cooling, "
    "load balancing, and power management policies."
)
bullet(
    "Portfolio and Inventory Control: Continuous and mixed action choices make actor-critic "
    "methods useful in financial and operational decision problems."
)
bullet(
    "Recommendation and Personalization: These methods can optimize long-term engagement or "
    "retention through adaptive user interaction policies."
)

heading13("3.4.4 Advantages and Challenges", space_before=6)
paragraph("Advantages:")
bullet(
    "Combines direct policy optimization with value estimation, often improving learning "
    "efficiency."
)
bullet("Works naturally in continuous action spaces where value-based methods struggle.")
bullet(
    "Scales well with deep neural networks and supports many state-of-the-art RL systems."
)
bullet(
    "Can incorporate advanced objectives such as entropy maximization, trust-region updates, and "
    "distributional estimates."
)
paragraph("Challenges:")
bullet(
    "Training can still be unstable because actor and critic errors influence each other."
)
bullet(
    "Performance is often sensitive to hyperparameters, reward scaling, and network architecture."
)
bullet(
    "Many methods remain sample inefficient in large real-world tasks without simulators or "
    "offline data."
)
bullet(
    "Critic bias or inaccurate advantage estimates can mislead the actor and slow convergence."
)
bullet(
    "Deployment in safety-critical domains requires additional constraints beyond reward "
    "maximization."
)

chapter("CHAPTER 4: COMPARISON OF REINFORCEMENT LEARNING APPROACHES")

paragraph(
    "The major reinforcement learning approaches differ in how they represent knowledge, how they "
    "learn from experience, and what kinds of environments they handle most effectively. A useful "
    "comparison can be made across dimensions such as model usage, sample efficiency, action-space "
    "compatibility, planning ability, and computational complexity."
)
blank()
centered("Table 1: Detailed Comparison of Reinforcement Learning Approaches")
blank()
paragraph(
    "From the comparison above, several important observations can be made:"
)
bullet(
    "Model-based RL is often the most sample efficient because it can plan with a learned or known "
    "model, but its success depends heavily on model accuracy."
)
bullet(
    "Value-based RL is attractive for discrete-action problems because it is conceptually direct "
    "and supported by mature algorithms such as Q-learning and DQN."
)
bullet(
    "Policy-based RL is especially useful in continuous-action and stochastic-decision settings, "
    "though it can suffer from high-variance updates."
)
bullet(
    "Actor-critic RL provides a practical compromise by combining policy optimization with value "
    "estimation, which is why it underpins many modern deep RL systems."
)

chapter("CHAPTER 5: POPULAR REINFORCEMENT LEARNING ALGORITHMS")

paragraph(
    "While the previous chapter introduced the main RL approach families, this chapter presents a "
    "standalone view of the most important reinforcement learning algorithms and the situations in "
    "which they are commonly used."
)
blank()
centered("Table 2: Summary of Major Reinforcement Learning Algorithms")
blank()
paragraph(
    "In practice, algorithm selection depends on whether the task has discrete or continuous "
    "actions, whether data collection is online or offline, whether a model of the environment is "
    "available, and how much stability or sample efficiency is required."
)

chapter("CHAPTER 6: APPLICATIONS OF REINFORCEMENT LEARNING")

paragraph(
    "Reinforcement learning is now applied across many sectors where systems must make repeated "
    "decisions under uncertainty. Its greatest value appears in settings that require adaptation, "
    "planning, and optimization over time rather than single-step prediction."
)

heading13("6.1 Robotics and Automation")
paragraph(
    "Robotics is one of the most natural application domains for reinforcement learning because "
    "robots must perceive, decide, and act continuously in changing physical environments."
)
bullet(
    "Industrial Robots: RL can optimize assembly, pick-and-place, and repetitive manufacturing "
    "tasks by improving precision and reducing wasted motion."
)
bullet(
    "Warehouse Automation: Mobile robots learn navigation and coordination strategies for routing, "
    "item retrieval, and congestion reduction."
)
bullet(
    "Manipulation and Grasping: RL helps robotic arms learn how to handle unfamiliar objects with "
    "limited hand-crafted rules."
)
bullet(
    "Adaptive Process Control: Automated systems can tune control policies for temperature, flow, "
    "pressure, or machine scheduling in real time."
)

heading13("6.2 Autonomous Vehicles and Mobility")
paragraph(
    "Transportation systems involve constant decision making under uncertainty, making them strong "
    "candidates for reinforcement learning methods."
)
bullet(
    "Self-Driving Cars: RL can support lane selection, adaptive cruise control, path planning, and "
    "decision making in complex traffic scenarios."
)
bullet(
    "Traffic Signal Optimization: City-scale traffic controllers can learn signal timing policies "
    "that reduce congestion and travel time."
)
bullet(
    "Fleet and Route Management: Logistics systems can optimize dispatching and routing decisions "
    "over time rather than treating each choice independently."
)
bullet(
    "Autonomous Drones: RL can improve navigation, obstacle avoidance, and mission planning in "
    "dynamic airspace."
)

heading13("6.3 Gaming and Strategic Decision Making")
bullet(
    "Board and Video Games: RL achieved landmark success in Atari, Go, Chess, StarCraft II, and "
    "Dota 2 by learning strategies that require long-term planning."
)
bullet(
    "Game AI Development: Developers use RL to create non-player characters that adapt to player "
    "behavior and provide more realistic challenge."
)
bullet(
    "Simulation-Based Training: Strategic environments allow RL agents to practice at scale using "
    "self-play and simulated opponents."
)
bullet(
    "Operations Research Analogues: Many planning and scheduling tasks resemble strategy games and "
    "can benefit from RL-based search and policy learning."
)
bullet(
    "Decision Support: Learned policies can suggest high-quality moves to human players or analysts "
    "in complex planning settings."
)

heading13("6.4 Finance, Operations, and Resource Management")
bullet(
    "Algorithmic Trading: RL can optimize sequences of buy, sell, and hold actions under changing "
    "market conditions and delayed returns."
)
bullet(
    "Portfolio Management: Agents can learn long-term asset allocation strategies that balance "
    "risk and reward."
)
bullet(
    "Inventory and Supply Chains: RL supports replenishment, warehouse flow, and dynamic pricing "
    "decisions under uncertain demand."
)
bullet(
    "Cloud and Data Center Control: Resource allocation, server scheduling, and cooling policies "
    "can be optimized continuously using RL."
)
bullet(
    "Energy Management: Smart grids and battery systems can learn control policies that improve "
    "efficiency and resilience over time."
)

heading13("6.5 Healthcare, Personalization, and Language Systems")
bullet(
    "Treatment Planning: RL can help design adaptive intervention policies for dosing, chronic "
    "disease management, and personalized treatment scheduling."
)
bullet(
    "Recommendation Systems: Platforms can optimize long-term engagement by deciding what content, "
    "product, or message to show next."
)
bullet(
    "Dialogue Management: Conversational systems can learn response strategies that improve overall "
    "user satisfaction across a multi-turn interaction."
)
bullet(
    "Education Technology: Intelligent tutoring systems can personalize exercises and hints based "
    "on how students respond over time."
)
bullet(
    "Language-Model Alignment: Reinforcement learning from human or AI feedback is used to improve "
    "helpfulness, safety, and instruction following in modern language models."
)

chapter("CHAPTER 7: ADVANTAGES AND DISADVANTAGES OF REINFORCEMENT LEARNING")

heading13("7.1 Advantages of Reinforcement Learning")
bullet(
    "Learns Sequential Strategies: RL is designed for long-horizon decision problems where actions "
    "have delayed consequences."
)
bullet(
    "No Need for Fully Labeled Data: The agent can learn from rewards and interaction rather than "
    "requiring the correct answer for every state."
)
bullet(
    "Adaptation and Continuous Improvement: RL agents can keep updating their policies as they "
    "gather new experience."
)
bullet(
    "Discovery of Novel Solutions: Agents may uncover strategies that human designers would not "
    "have programmed explicitly."
)
bullet(
    "Broad Applicability: RL can be used in control, robotics, games, finance, personalization, "
    "and many other domains."
)

heading13("7.2 Disadvantages of Reinforcement Learning")
bullet(
    "Sample Inefficiency: Many RL algorithms require very large amounts of interaction before they "
    "become effective."
)
bullet(
    "Reward Design Difficulty: Poorly designed rewards can lead the agent to exploit shortcuts or "
    "learn behavior that does not match the true objective."
)
bullet(
    "Training Instability: Deep RL systems can be sensitive to hyperparameters, initialization, and "
    "environment design."
)
bullet(
    "Safety Risks: Exploring unknown actions in real-world systems can be expensive or dangerous."
)
bullet(
    "High Computational Cost: Large-scale RL often depends on simulation, parallel data "
    "collection, and powerful hardware."
)

chapter("CHAPTER 8: CHALLENGES IN REINFORCEMENT LEARNING")

heading13("8.1 Sample Efficiency and Data Collection")
paragraph(
    "A major challenge in reinforcement learning is sample efficiency. Unlike many supervised "
    "learning systems that train on fixed datasets, RL agents must generate their own data through "
    "interaction. In real environments, each trial may consume time, money, or physical wear. This "
    "makes simulation, model-based methods, offline datasets, and transfer learning especially "
    "important for practical RL."
)

heading13("8.2 Reward Design and Credit Assignment")
paragraph(
    "Reward engineering is one of the most delicate parts of building an RL system. If the reward "
    "function fails to capture the true objective, the agent may optimize the wrong behavior. This "
    "problem is often called reward hacking or specification gaming. A system may maximize reward "
    "numerically while violating the spirit of the task."
)
paragraph(
    "Closely related is the credit assignment problem: when rewards arrive late, the agent must "
    "determine which earlier actions actually contributed to success or failure. Long horizons, "
    "sparse rewards, and noisy transitions make this challenge especially severe."
)

heading13("8.3 Safety, Ethics, and Reliability")
paragraph(
    "Deploying reinforcement learning in real-world systems raises safety and ethical concerns. "
    "Autonomous agents may encounter states not seen during training, exploit unsafe shortcuts, or "
    "produce unintended outcomes when objectives are poorly constrained. In healthcare, finance, "
    "transportation, and public systems, reliability, fairness, accountability, and human oversight "
    "are essential requirements rather than optional improvements."
)

heading13("8.4 Stability, Generalization, and Interpretability")
paragraph(
    "Many deep RL methods are difficult to train reliably. Small changes in hyperparameters, reward "
    "scales, network architectures, or environment dynamics can cause large differences in results. "
    "Even when training succeeds, the learned policy may fail to generalize beyond the training "
    "distribution. Interpretability is another concern, since complex policies may act effectively "
    "without being easy for humans to understand or trust."
)

heading13("8.5 Sim-to-Real Transfer and Deployment")
paragraph(
    "A common strategy is to train RL agents in simulation and then transfer them to real-world "
    "systems. However, the gap between simulation and reality can be substantial. Sensor noise, "
    "unmodeled physics, latency, hardware variation, and environmental uncertainty may all reduce "
    "performance after deployment. Domain randomization, robust control, online adaptation, and "
    "careful testing are used to narrow this sim-to-real gap."
)

chapter("CHAPTER 9: FUTURE SCOPE OF REINFORCEMENT LEARNING")

paragraph(
    "The future of reinforcement learning lies in making agents more efficient, safer, more "
    "generalizable, and better integrated with other AI systems. Several emerging directions are "
    "already shaping the next phase of RL research and application."
)

heading13("9.1 Reinforcement Learning with Foundation Models and LLM Agents")
paragraph(
    "Large foundation models can provide prior knowledge, language understanding, and world "
    "reasoning that help RL agents act in richer environments. At the same time, reinforcement "
    "learning is being used to align language models with human preferences, improve reasoning, and "
    "train agents that can plan over longer tool-using workflows."
)

heading13("9.2 Offline and Batch Reinforcement Learning")
paragraph(
    "Offline RL aims to learn strong policies from previously collected datasets without requiring "
    "constant online interaction. This direction is especially valuable in domains where new data "
    "collection is risky or expensive, such as medicine, autonomous driving, and industrial "
    "operations. It may become one of the most important bridges between RL research and real-world "
    "adoption."
)

heading13("9.3 Multi-Agent Reinforcement Learning")
paragraph(
    "Many real environments contain multiple decision makers that cooperate, compete, or negotiate. "
    "Multi-agent RL studies how such systems learn in shared environments and is important for "
    "robot teams, communication networks, market simulation, defense planning, and social "
    "interaction modeling."
)

heading13("9.4 Safe, Explainable, and Human-in-the-Loop RL")
paragraph(
    "Future RL systems will need stronger safety guarantees, clearer explanations, and better ways "
    "to incorporate human guidance. Human feedback, demonstrations, constraints, and oversight will "
    "play a larger role in shaping agents that are not only effective but also trustworthy and "
    "aligned with practical goals."
)

heading13("9.5 Robotics and Embodied Intelligence")
paragraph(
    "Embodied AI is likely to be one of the most important long-term destinations for reinforcement "
    "learning. As simulation, sensing, and robot hardware improve, RL will be increasingly used for "
    "household robots, warehouse systems, assistive devices, autonomous exploration, and adaptive "
    "physical interaction."
)

heading13("9.6 Resource-Efficient and Edge Reinforcement Learning")
paragraph(
    "For RL to expand beyond research labs, agents must become more computationally efficient. "
    "Model compression, lightweight world models, better exploration, and energy-efficient training "
    "will enable RL on edge devices, embedded systems, and real-time applications where latency and "
    "hardware limits matter."
)

chapter("CHAPTER 10: CONCLUSION")

paragraph(
    "Reinforcement learning is a powerful machine learning paradigm for solving sequential decision-"
    "making problems through interaction and reward. Unlike methods that depend on labeled examples, "
    "RL allows an agent to learn behavior by experiencing consequences and improving over time."
)
paragraph(
    "This report examined the definition, history, importance, and core concepts of reinforcement "
    "learning, including the agent-environment loop, policies, value functions, exploration, and "
    "Markov decision processes. It also explored the major families of RL methods: model-based, "
    "value-based, policy-based, and actor-critic approaches."
)
paragraph(
    "Reinforcement learning has already demonstrated major success in games, robotics, mobility, "
    "finance, personalization, and language-model alignment. Its ability to optimize long-term "
    "behavior makes it especially valuable in domains where fixed rules are insufficient."
)
paragraph(
    "At the same time, RL still faces practical challenges including sample inefficiency, reward "
    "design, instability, safety, and deployment difficulty. Addressing these issues is essential "
    "for broader real-world adoption and for building systems that are both effective and "
    "trustworthy."
)
paragraph(
    "In conclusion, reinforcement learning represents one of the most exciting directions in modern "
    "artificial intelligence. As algorithms become safer, more efficient, and more closely combined "
    "with other AI technologies, RL is expected to play an increasingly important role in shaping "
    "autonomous and adaptive systems of the future."
)
blank()
content.append(("chapter", "REFERENCES"))
blank()
paragraph(
    "[1] Sutton, R. S., and Barto, A. G. (2018). Reinforcement Learning: An Introduction (2nd ed.). "
    "MIT Press."
)
paragraph(
    "[2] Bellman, R. (1957). Dynamic Programming. Princeton University Press."
)
paragraph(
    "[3] Watkins, C. J. C. H., and Dayan, P. (1992). Q-learning. Machine Learning, 8(3-4), 279-292."
)
paragraph(
    "[4] Mnih, V., Kavukcuoglu, K., Silver, D., et al. (2015). Human-level control through deep "
    "reinforcement learning. Nature, 518(7540), 529-533."
)
paragraph(
    "[5] Silver, D., Huang, A., Maddison, C. J., et al. (2016). Mastering the game of Go with deep "
    "neural networks and tree search. Nature, 529(7587), 484-489."
)
paragraph(
    "[6] Lillicrap, T. P., Hunt, J. J., Pritzel, A., et al. (2015). Continuous control with deep "
    "reinforcement learning. arXiv:1509.02971."
)
paragraph(
    "[7] Schulman, J., Wolski, F., Dhariwal, P., Radford, A., and Klimov, O. (2017). Proximal "
    "Policy Optimization Algorithms. arXiv:1707.06347."
)
paragraph(
    "[8] Haarnoja, T., Zhou, A., Abbeel, P., and Levine, S. (2018). Soft Actor-Critic: Off-Policy "
    "Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor. Proceedings of ICML."
)


def render(doc: Document) -> None:
    for kind, value in content:
        if kind == "blank":
            add_paragraph(doc, "", font_size=12, bold=False, space_after=6)
        elif kind == "chapter":
            add_paragraph(
                doc,
                value,
                alignment=WD_ALIGN_PARAGRAPH.CENTER,
                font_size=15,
                bold=True,
                space_before=12,
                space_after=6,
            )
        elif kind == "heading13":
            before, title = value.split("|", 1)
            add_paragraph(
                doc,
                title,
                font_size=13,
                bold=True,
                space_before=int(before),
                space_after=6,
            )
        elif kind == "heading14":
            before, title = value.split("|", 1)
            add_paragraph(
                doc,
                title,
                font_size=14,
                bold=True,
                space_before=int(before),
                space_after=6,
            )
        elif kind == "paragraph":
            add_paragraph(doc, value, font_size=12, bold=False, space_before=None, space_after=6)
        elif kind == "bullet":
            add_paragraph(
                doc,
                value,
                style="List Bullet",
                font_size=12,
                bold=False,
                space_before=None,
                space_after=6,
            )
        elif kind == "figure":
            add_paragraph(doc, value, font_size=12, bold=False, space_before=None, space_after=6)
        elif kind == "centered":
            add_paragraph(
                doc,
                value,
                alignment=WD_ALIGN_PARAGRAPH.CENTER,
                font_size=12,
                bold=False,
                space_before=None,
                space_after=6,
            )


def main() -> None:
    doc = Document(TEMPLATE_PATH)
    clear_document_body(doc)
    render(doc)
    doc.save(OUTPUT_PATH)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
