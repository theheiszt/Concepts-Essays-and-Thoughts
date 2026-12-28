# What shape does a language model have?

**An experiment in seeing what changes between a prompt and an answer**

### [▶ Launch the interactive demo](https://theheiszt.github.io/Concepts-Essays-and-Thoughts/)

Choose **lead 4 steps** and press **Play**. Pause at **Scores**, then switch to **lead 8 steps**. Compare the trained model’s strongest prediction with the arithmetic check.

To run it offline, open [index.html](index.html), select **Download raw file**, and open the saved file in a browser.

**More essays**

- [DDART, a piece of digital art you can hang on the wall](ddart-artwork-you-can-hang.md)
- [The Three Laws of Robotics and the missing measurement](three-laws-of-robotics.md)

The most revealing part of this experiment is what stays the same. The two prompts produce different answers. Yet every distance in the first pass is identical across the two runs at each corresponding layer. If we only looked at the shape, we would miss the difference that determines the answer.

## A dot called motor calibration

Imagine opening a memory viewer and finding a point labelled *motor calibration*. Zoom in and it breaks into smaller points for a lead screw, a stepper motor and a driver. What did we just discover?

First ask what created the dot. An application might save a conversation, split it into passages, run each passage through a separate embedding model and group nearby vectors. A summarizer might supply the title. Zooming could reveal records the interface hid at a coarser scale. Every step is useful for browsing. None requires the answering model to have a corresponding unit called motor calibration.

There is real geometry in the computation. To see it, we need to specify which quantities we measured, when we measured them and what the picture leaves out.

## From a question to one prediction

Consider a mechanical axis with 3,200 commanded microsteps per screw revolution and a direct drive. With a lead of 4 mm per revolution, the axis needs 800 microsteps per millimetre. Double the lead to 8 mm and the answer falls to 400. The conversation title could stay exactly the same. A single character changes the result.

An assistant application may assemble instructions, conversation history, retrieved records and the current question. It may call a calculator and add the result to the next request. A useful trace gives those events their own lanes. Otherwise a precise answer from a calculator can easily be credited to the language model.

Here is the path through a typical decoder-only [Transformer](https://arxiv.org/abs/1706.03762). Implementations vary, especially in how they handle position, normalization and attention.

1. **Tokenization.** A tokenizer turns text into a sequence of integer IDs. A token may include whitespace, a fragment of a word or part of a number. The ID indexes a vocabulary. Numerical closeness between IDs carries no reliable meaning.
2. **Embedding and position.** Each ID selects a row of learned numbers. The model also needs order information. Some architectures add a position vector. Others rotate pairs of query and key coordinates according to position. A token can begin with the same embedding in two sentences and acquire very different representations as context enters.
3. **Causal attention.** A head computes a query, key and value from each position’s current vector. For a query at position i, it scores permitted keys by a dot product divided by the square root of the key dimension. A causal mask excludes future positions. Softmax converts the remaining scores into weights that sum to one. The head returns the weighted sum of value vectors. Multiple heads can mix different information at once.
4. **Layer updates.** The attention output is projected and added into a running vector at each position. A feed-forward network transforms each position separately, typically with a nonlinear activation or gate, and adds another update. Normalization helps control scale. Subsequent layers can now use information brought together by earlier layers. The vector at a given layer and position is a snapshot of this computation.
5. **Readout.** The final representation at the last position, usually normalized, is projected into one score per vocabulary entry. These scores are called logits. Softmax exponentiates each score and divides by the sum of all exponentials. An advantage of two logit units corresponds to about 7.39 times the odds of one token versus the other at temperature one. That ratio says nothing by itself about whether either answer is true.
6. **Decoding.** A greedy decoder chooses the highest score. A sampling decoder can adjust temperature and [restrict the candidate set](https://arxiv.org/abs/1904.09751). The chosen token joins the context and the process repeats. Implementations often cache earlier keys and values to avoid recomputing the entire prefix. The application decides when to stop, display text or execute a tool request.

### Where the numbers came from

During pretraining, an [autoregressive language model](https://arxiv.org/abs/2005.14165) gets many opportunities to predict the actual next token in a sequence. A standard loss is the negative logarithm of the probability assigned to that token. Assigning it 0.01 incurs a larger penalty than assigning it 0.8. Backpropagation computes how parameters contributed to the loss, and an optimizer adjusts them across many examples. [Instruction tuning and preference training](https://arxiv.org/abs/2203.02155) can further shape which answers the model tends to produce.

Ordinary inference changes the activations as the input changes while leaving those parameters fixed. A saved conversation, cached attention keys and learned parameters can all influence a later answer through different paths. Calling all three “memory” obscures where to look when an answer goes wrong.

## A shape you can inspect

The companion animation uses a deliberately small model with six coordinates, two attention blocks and a seven-entry vocabulary. Its weights were set by hand. It omits normalization and uses one scalar attention head per block. It demonstrates how information moves through a calculation. It has no general ability to divide numbers. The independent check is always 3,200 divided by the screw lead.

Follow the first pass. The token for 4 switches on coordinate one. The token for 8 switches on coordinate two. Both receive the same attention score because the key depends on their sum. The value depends on their difference, so the sign flips. At the final prompt position the middle token gets about 96% of the attention in either run. The weighted contribution travels in opposite directions. This is a concrete reason to inspect the values alongside the [attention weights](https://aclanthology.org/N19-1357/).

The animation displays a square table for each stage. A cell compares two rows by subtracting corresponding coordinates, squaring the differences, summing and taking the square root. This is Euclidean distance. It uses all six coordinates. In the first pass the distance between *lead* and *steps* grows from 0.20 to 1.38 to 3.48. That pattern holds for both prompts.

Why? Exchanging the first two coordinates and reversing the signs of the last two preserves lengths and angles. The entire first-pass configuration undergoes that transformation when the middle token changes. The output head stays fixed. It favours 800 when coordinate six is positive and 400 when it is negative. **The shape stays the same while its orientation relative to the reader changes.** On the next pass, a flag for the generated number makes the unit token win.

A three-dimensional picture could show a rotating arrangement of points. The distance tables show exactly what that picture cannot settle. To understand a prediction, include the direction the output head reads and the scores it produces. For larger datasets, [UMAP](https://arxiv.org/abs/1802.03426) or [t-SNE](https://distill.pub/2016/misread-tsne/) can help explore neighbourhoods. Keep the original vectors and check the distances that matter. Refitting a projection separately at every frame can introduce apparent motion of its own.

## When the trained model gets it wrong

I compared the hand-built demonstration with a tiny single-head attention classifier trained from scratch. The classifier sees four tokens, for example `3200 lead 4 steps`, and chooses one numerical class. The demo has 3,200 built into its task. Both face the same arithmetic question. Neither is a pretrained chat model.

| Lead | Arithmetic | Hand-built | Trained | Probability assigned to wrong choice, seed 42 |
|---|---:|---:|---:|---:|
| 4 mm | 800 | 800 | 1,600 | 99.22% |
| 8 mm | 400 | 400 | 200 | 97.90% |

Training covered six step counts and four leads, with these two combinations removed. Every run with seeds 0 through 8 and 42 fit all 22 training cases and made the same two errors. The other leads paired with 3,200 were **2 and 16**. Their correct outputs were **1,600 and 200**. In the seed 42 run, those examples were also the closest training cases in Euclidean distance at the last hidden layer for the respective test prompts.

This pattern suggests a shortcut. Each number has its own embedding, with no built-in numerical order. The loss rewards fitting the training labels. Nothing in those 22 labels uniquely specifies division. Softmax can put almost all probability on the best-scoring class even when it is wrong. Nearest neighbours are evidence of similarity, not a proof of the causal mechanism. Two held-out cases cannot establish a general error rate.

Run [train.py](train.py) with Python 3 and NumPy to regenerate [trace.json](trace.json). Change the seed in default_rng to repeat the other runs. The HTML embeds the seed 42 trace for offline use. Regenerating the JSON alone leaves the HTML unchanged.

For a separate chat model comparison, start your local llama.cpp chat server on port 8080 and run `python local_compare.py` using [this script](local_compare.py). It sends two natural-language questions to localhost and saves the replies to a new local-results.json. Exact match requires just the integer. Review the raw replies for formatting differences. No chat-model results are claimed here.

## Can another model help retrieve a fact?

The [Plato’s Key research report](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key) describes an intervention with a family resemblance to this example. Researchers collected corresponding subject representations from pairs of frozen models. They centred the representations, fitted an orthogonal alignment and a scale using shared examples, and inserted a transformed donor vector at a selected subject position in the recipient. The recipient then continued computing. This changes the input to later layers. Rotating a plot on a monitor changes only the display.

**Reported observation.** Across the tested pairs, the researchers identified 9,399 cases where the recipient missed a direct question but succeeded with a paraphrase or examples. The intervention recovered 2,302 of those cases, about 24.5%. The denominator matters. These were selected failures with independent evidence of recoverability. The alignment required fitting even though the underlying models stayed frozen.

**Working hypothesis.** A model can sometimes form an ineffective cue for information it can use under other conditions. A compatible cue from another model may help. Alternative prompts, shuffled pairings, random transformations and previously unseen subjects help distinguish that account from simpler effects. A successful swap alone cannot establish exactly how much information the donor supplied.

**Metaphor.** Calling this a shared shape of reality invites a useful question about which relationships survive a change of coordinates. The study tested factual recall. It leaves open how far that geometry extends to other tasks.

## What would count as evidence?

For a real model, capture the exact prompt, tokenizer, model revision, token position and layer. Record the input and output of each block for a small set of positions. Compare the same answer candidates under the same prefix. If a candidate spans several tokens, score its entire continuation by summing conditional log probabilities. A first-token comparison can miss the distinguishing digit.

Then change one input at a time. Swap 4 for 8, paraphrase the question, remove the retrieved note, or disable the calculator. Keep decoding settings fixed. Inspect the answer and the score difference separately. With internal access, replace a selected activation and compare against an unchanged run and a matched control. With text-only access, report only the observed responses. Leave inaccessible layers blank.

One could repeat this procedure across training checkpoints to ask when an internal signal begins to predict errors, and whether intervening on it changes how often the system requests verification. That is a test of functional self-monitoring. Sentience concerns whether there is anything it feels like to be the system. [Research on indicators of machine consciousness](https://arxiv.org/abs/2308.08708) considers several competing theoretical accounts. This experiment supplies no validated threshold for subjective experience.

The most useful question to ask of a moving point is simple. **What would change in the answer if we changed the quantity behind that point?** In the little model, we can trace the answer all the way from a sign change to a different number on screen. That is a modest result, and one a reader can check.
