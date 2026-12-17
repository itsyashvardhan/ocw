---
title: "Lecture 01: Course Introduction"
course: "ELL881 / AIL821: Large Language Models, Introduction and Recent Advances, Semester I 2024-25"
lecture_number: 1
lecturer: "Prof. Tanmoy Chakraborty"
date: 2024-07-22
source_url: "https://youtu.be/zMn37YxPD6I"
slides_url: "https://lcs2-iitd.github.io/ELL881-AIL821-2401/static_files/presentations/1.pdf"
tags:
  - ELL881
  - AIL821
  - lecture-notes
  - module-overview
  - course-logistics
  - assessment
  - academic-integrity
  - language-model
  - llm-history
  - scaling
  - transformer
---

# Lecture 01: Course Introduction

> [!NOTE]
> **In one paragraph**
>
> The first lecture does two jobs. It sets up the course: who teaches it, when it meets, how the marks are split, what the project is, what counts as cheating, and which five modules the semester runs through. Then it gives the vocabulary the rest of the course assumes: what a language model is, what "large" adds to that, where the idea came from, and why a separate course on it exists at all. Nothing here is proved. It is the map, and the arguments come later.

## How these notes were made

| Item | Value |
| --- | --- |
| Lecture | 01, Course Introduction, delivered 22 July 2024 |
| Recording | 45 min 13 s, uploaded 28 July 2024, https://youtu.be/zMn37YxPD6I |
| Slides | 20 pages, https://lcs2-iitd.github.io/ELL881-AIL821-2401/static_files/presentations/1.pdf |
| Content | Auto-captions cross-checked against the slides. Where the two disagree, section 17 records the disagreement instead of smoothing it over |
| Notation | A callout titled "Added context" marks an explanation that goes past what the lecture said |

## Contents

- [Logistics and assessment](#3-logistics-and-assessment)
- [The course project](#4-the-course-project)
- [What the course covers](#6-what-the-course-covers-the-five-modules)
- [What it assumes and what it skips](#7-what-the-course-assumes-and-what-it-does-not-cover)
- [Language models from first principles](#9-what-a-language-model-is)
- [What "large" means](#10-what-makes-a-language-model-large)
- [How the field got here](#12-how-the-field-got-here)
- [Why this course exists](#14-why-this-course-exists)
- [Citation checks](#17-points-to-verify-before-citing-them)

## 1. The lecture at a glance

| Item | Value |
| --- | --- |
| Length | 45 min 13 s |
| Position | First lecture of the course, before the five modules start |
| Delivered | Monday, 22 July 2024 |
| Uploaded | 28 July 2024 |
| Chapters | 13, from "Course introduction" at 0:00 to "Limitations and conclusion" at 42:13 |
| Shape | Roughly the first third is administration, the second third is the five modules, the last third is language models and their history |

The chapter list is worth keeping, because it is the lecture's own outline:

| Time | Chapter |
| --- | --- |
| 0:00 | Course introduction |
| 1:26 | Course policies and projects |
| 4:26 | Course content overview |
| 9:34 | Prerequisites and resources |
| 12:39 | Language modeling basics |
| 17:20 | What are LLMs? |
| 21:14 | Evolution of AI and LLMs |
| 24:45 | History of chatbots and NLP |
| 27:39 | The Transformer era |
| 33:00 | Scaling and model wars |
| 37:23 | ChatGPT and modern models |
| 39:25 | Why study LLMs? |
| 42:13 | Limitations and conclusion |

## 2. Who teaches the course

Tanmoy Chakraborty leads it. He is an associate professor in the Electrical Engineering department, is associated with the School of AI, and works in NLP. He describes the course as an advanced postgraduate course, and says the introductory material on language models is deliberately kept short so the semester can spend its time on recent advances.

| Person | Affiliation | Role |
| --- | --- | --- |
| Tanmoy Chakraborty | IIT Delhi | Lead instructor |
| Yatin Nandwani | IBM Research | Co-instructor |
| Dinesh Raghu | IBM Research | Co-instructor |
| Gaurav Pandey | IBM Research | Co-instructor |
| Manish Gupta | Microsoft | Co-instructor |
| Sourish Dasgupta | DA-IICT | Co-instructor |
| Anwoy Chatterjee | IIT Delhi | Teaching assistant, Tanmoy's PhD student |

> [!NOTE]
> **Added context**
>
> The lecture does not say why six instructors teach one course. What the deck does show is where the material comes from: the acknowledgements page credits graduate courses at CMU, Stanford, UMBC, Michigan and elsewhere. Treat those attributions as a reading list as much as a credit.

## 3. Logistics and assessment

| Item | What applies |
| --- | --- |
| Slot | H: Monday and Wednesday 11:00 to 12:00, Thursday 12:00 to 13:00 |
| Room | II-301 on the slides, Bharti-301 on the course site (see section 17) |
| Office hours | Monday 17:00 to 17:30, from the course site |
| Announcements | Piazza |
| Submissions | Moodle |
| Course site | https://lcs2-iitd.github.io/ELL881-AIL821-2401/ |
| Recordings | YouTube channel @lcs2575 |
| Audit | B minus is the threshold to pass as an auditor |
| Grading scheme | Not settled at the time of the lecture; the slide says TBD |

The marks split, as given on the slide and confirmed in speech:

| Component | Weight | Detail |
| --- | --- | --- |
| Minor exam | 15% | |
| Major exam | 25% | |
| Quizzes | 10% | Two quizzes, one before the minor and one after |
| Assignment | 20% | One assignment only, done individually |
| Mini-project | 30% | Group work, one or two students per group |
| Total | 100% | |

```mermaid
pie showData
    title Assessment split
    "Minor exam" : 15
    "Major exam" : 25
    "Quizzes (2)" : 10
    "Assignment (1)" : 20
    "Mini-project" : 30
```

Two things are worth noticing in that table. The exams plus quizzes come to half the grade, and the project alone is worth more than the major exam. Treat the numbers as the plan at the start of the semester rather than a contract.

> [!IMPORTANT]
> **Read the quiz line carefully**
>
> Two quizzes, 10% together. The audio sounds like 10 each, which would take the total past 100. The slide's arithmetic is the reliable reading, and section 17 lists the ambiguity.

## 4. The course project

The project is the centre of the course in his telling, and he spends more time on it than on any other administrative item.

| Deliverable | Weight | Detail |
| --- | --- | --- |
| Final report | 15% | 8 pages, ACL format, encouraged to post on arXiv |
| Dataset and code repository | 5% | Your own GitHub link |
| Final presentation | 10% | At the end of the course |
| Total | 30% | Matches the mini-project line in the marks split |

- Groups are one or two students, minimum one and maximum two.
- Problem statements and datasets would be floated in about ten to fifteen days, but a group may propose its own idea if it is strong enough.
- The expectation is a new model, evaluated and benchmarked against baselines, with a presentation and a written report.
- There is a Best Project Award, and groups are encouraged to aim the work at a conference or journal.

> [!NOTE]
> **Added context**
>
> ACL format is the two-column template used by the Association for Computational Linguistics conferences, with a fixed page budget for the body and separate allowances for references and appendices. The lecture gives the page count as 8 and does not discuss the allowance, so check the current template's rules before trimming a report to fit.

## 5. Academic integrity and the GenAI policy

This part is short, specific, and stricter than the rest of the lecture.

- Assignments are individual. Do not share any part of your code.
- Do not copy any part of a report from online sources or published work. If you reuse something, cite it.
- Discussing an assignment with classmates is allowed. If you do, name them in the report. The same applies to discussions outside your project group.
- Do not use GenAI tools such as ChatGPT for assignments, quizzes or reports.
- Enforcement is automated where it can be: pairwise plagiarism checks on submitted code, a check on the probability that submitted text was machine generated, and plagiarism checks on project reports against web sources.
- The penalty is described as negative, with the possibility of an F grade or a referral to the institute's disciplinary committee.

> [!WARNING]
> **This is a policy, not a fact about the world**
>
> Course policies change between offerings, and this one is stated for Semester I 2024-25. If you are citing what the course allows, cite the current course page or the instructor, not these notes.

## 6. What the course covers: the five modules

The semester is five modules. He presents them as a stack: basics first, then the machinery, then how models learn, then what makes them usable, then what goes wrong.

```mermaid
flowchart TB
    C["ELL881 / AIL821<br/>five modules"]
    C --> B["1. Basics"]
    C --> A["2. Architecture"]
    C --> L["3. Learnability"]
    C --> U["4. User Acceptability"]
    C --> E["5. Ethics and Miscellaneous"]
    B --> B1["Intro to NLP, language models,<br/>word embeddings, neural LMs"]
    A --> A1["Transformer, encoder and decoder<br/>variants, decoding, advanced<br/>attention, mixture of experts"]
    L --> L1["Scaling laws, instruction tuning,<br/>in-context learning, alignment,<br/>distillation and PEFT, efficient inference"]
    U --> U1["RAG, multilingual, tool use,<br/>reasoning, vision language,<br/>long context, model editing"]
    E --> E1["Bias, toxicity, hallucination,<br/>interpretability, state space models"]
```

| Module | The question it answers | Topics as listed |
| --- | --- | --- |
| Basics | What did NLP look like before LLMs, and what does a language model do? | Introduction, intro to NLP, intro to language models, word embeddings (Word2Vec, GloVe), neural LMs (CNN, RNN, seq2seq, attention) |
| Architecture | How is an LLM built, and how do the variants differ? | Intro to the Transformer, decoder-only and prefix LMs, decoding strategies, encoder-only and encoder-decoder LMs, advanced attention, mixture of experts |
| Learnability | How does a model get good, and how do we make it cheap? | Scaling laws, instruction fine-tuning, in-context learning, alignment, distillation and PEFT, efficient and constrained inference |
| User Acceptability | What does it take to use one in practice? | RAG, multilingual LMs, tool-augmented LMs, reasoning, vision language models, long context, model editing |
| Ethics and Miscellaneous | What goes wrong, and what comes after the Transformer? | Bias, toxicity and hallucination, interpretability, state space models |

What each module is for, in the order he presents them:

- **Basics.** It exists because everything after it assumes the pre-LLM vocabulary. He gives it a couple of weeks at most, so the time goes on the transition into neural NLP rather than on classical NLP in detail.
- **Architecture.** The module about the machine: one architecture, three training shapes, and the attention variants that separate a vanilla Transformer from a modern open model. Mixture of experts arrives here as the newest architectural choice, with modules of different expertise wired together by a gate.
- **Learnability.** The module about how capability is bought, and then made cheap. Scaling first, then what is added on top of a pretrained model (instruction tuning, alignment), then the ways of moving that capability into something smaller and faster. Inference cost counts as a topic in its own right, because a model too slow to serve is not usable.
- **User Acceptability.** The module about the gap between a model that scores well and a model people can use: grounding it in retrieved facts (RAG), running it in many languages, giving it tools, making it reason, letting it see images, letting it take long inputs. Code is singled out for long context, because code carries long-range dependencies that most models handle badly.
- **Ethics and Miscellaneous.** Two concerns that turn out to be one, what goes wrong and how to see why: bias, toxicity and hallucination on one side, interpretability on the other. State space models close the semester as the candidate architecture after the Transformer.

> [!IMPORTANT]
> **The five modules, as a question**
>
> Be able to name each module, the question it answers, and one topic inside it. The table above is the whole answer, and later lectures assume you know which module you are in.

## 7. What the course assumes, and what it does not cover

| Level | Requirement |
| --- | --- |
| Personal | Excitement about language, willingness to learn. He says no course has a real prerequisite list beyond this |
| Mandatory | Data structures and algorithms, machine learning, Python programming |
| Desirable | NLP, deep learning |

What the course will not do:

- Teach the details of NLP, machine learning or deep learning. Those are separate courses; the slide points to the NLP course and the course site points to its Winter 2024 and Winter 2023 offerings.
- Teach coding. Python, Hugging Face and Colab or Kaggle fluency are assumed, not taught.
- Cover generative models for anything other than text. No Stable Diffusion, no Midjourney. Large multimodal models exist and are mentioned, but are not the subject.

> [!WARNING]
> **The precursor course's code does not line up**
>
> The slide says the NLP details are covered in ELL884 and then links a site whose address is `sites.google.com/view/ell881`, which is also this course's number. The course site lists the precursor as "the basic NLP course" without a code. Section 17 keeps this open rather than picking one.

## 8. Resources and where to read

| Type | What he points to |
| --- | --- |
| Main reference | Jurafsky and Martin, Speech and Language Processing, free online at web.stanford.edu/~jurafsky/slp3. He calls it the bible for NLP |
| Other books | Manning and Schütze, Foundations of Statistical NLP; Eisenstein, Natural Language Processing; Goldberg, A Primer on Neural Network Models for NLP |
| Journals | Computational Linguistics, Natural Language Engineering, TACL, JMLR, TMLR |
| Conferences | ACL, EMNLP, NAACL, COLING, AAAI, IJCNLP, ICML, NeurIPS, ICLR, WWW, KDD, SIGIR |
| Paper archives | ACL Anthology for computational linguistics; arXiv cs.CL for everything, with notifications on |
| Course reading | The course site lists a suggested reading per lecture; for this one it is "A Survey of Deep Learning: From Activations to Transformers" (arXiv 2302.00722) |

There is no textbook for the course itself. He says he hopes there will be one by the end of the semester, which reads as a hint about a book in progress rather than a promise.

## 9. What a language model is

> [!NOTE]
> **Definition — Language model**
>
> A language model gives a probability distribution over a sequence of tokens. Given a sequence, it returns a number between 0 and 1 that says how likely that sequence is.

Three choices hide inside that definition, and the lecture touches all three. What counts as a token: a character, a word, a subword, a number. What counts as a sequence: any finite string over the vocabulary, grammatical or not, which is why the lecture uses "sentence" loosely and says so. And where the probabilities come from: a corpus, either counted directly or learned by a network.

The worked example from the slides uses a vocabulary of seven tokens, V = {arrived, delhi, have, is, monsoon, rains, the}:

| Sequence | Probability |
| --- | --- |
| the monsoon rains have arrived | 0.2 |
| monsoon the have rains arrived | 0.001 |

Same seven tokens, different order, two very different numbers. That is the whole point: the model is not checking grammar, it is ranking strings by how plausible they are, and word order carries most of the signal.

He then adds a second example in speech, where the ranking separates three different failures at once:

| Sequence | Probability | What separates it from the top row |
| --- | --- | --- |
| the mouse eats the cheese | 0.9 | The sensible one |
| the cheese eats the mouse | 0.2 | Grammatical, but the roles are wrong, so semantics and world knowledge push it down |
| the mouse cheese eat | 0.1 | Ungrammatical, so syntax pushes it down further |

The three rows are the argument for why one number can stand in for several kinds of knowledge: syntax, semantics and world knowledge all show up as a lower probability.

### The chain rule, and why generation is next-token prediction

The joint probability of a whole sequence is written P(x1, x2, ..., xL). The chain rule rewrites it as a product of conditionals:

P(x1, x2, ..., xL) = P(x1) · P(x2 | x1) · P(x3 | x1, x2) · ... · P(xL | x1, ..., x(L-1))

The lecture reads one term aloud: given "the monsoon rains have", what is the probability that the next token is "arrived"? The condition on the left of the bar is the context; the token on the right is the prediction.

> [!NOTE]
> **Added context**
>
> The reason this factorisation matters is a counting argument the lecture does not spell out. A distribution over sequences of length 20 from a vocabulary of 50,000 needs 50,000^20 numbers, which cannot be stored. The chain rule turns that one impossible table into 20 ordinary next-token distributions, each with 50,000 entries. Every language model in the course, statistical or neural, is a way of estimating that one small conditional.

Generation then follows mechanically: compute the distribution for the next token, sample one token from it, append it to the context, and repeat. This is what makes the model autoregressive, and it is why the same prompt can produce different text on different runs, since sampling is random.

```mermaid
flowchart LR
    A["Context:<br/>the monsoon rains have"] --> B["Language model"]
    B --> C["Probability distribution<br/>over vocabulary V"]
    C --> D["Sample one token"]
    D --> E["Append the token<br/>to the context"]
    E --> A
```

The slides draw the same thing as a black box: context in, a distribution over V out, with a note that autoregressive language models compute this distribution efficiently using deep neural networks. A plain feed-forward network with the context as input and the distribution as output is enough to make the idea concrete, which is where the neural language model lectures pick up.

### Vocabulary and dictionary are not the same thing

A vocabulary is built by walking a document and collecting the unique tokens. A dictionary is the ideal complete list of words in a language. The vocabulary is a sample, so it will be missing words that the document never used, and the model has no probability to give them.

> [!NOTE]
> **Added context**
>
> That gap is why tokenisation becomes a topic in its own right. If the vocabulary is a closed list built from a corpus, every unseen word is a problem; splitting words into subword units shrinks the problem to unseen combinations rather than unseen words. Tokenization is where the course picks this up.

| Term | Meaning as used here |
| --- | --- |
| Token | The unit the model reads and predicts; a character, subword or word |
| Context | The tokens already seen, which condition the next prediction |
| Autoregressive | Generating one token at a time, feeding each back as context |
| Sampling | Drawing the next token from the predicted distribution rather than taking the top one |

## 10. What makes a language model large

"Large" covers two things at once: the number of parameters in the model, and the number of tokens it was trained on. He is explicit that there is no formal threshold, then gives the working convention of the moment: above about 7 billion parameters a model is called large, below that it is called small, with 1 to 2 billion firmly in the small camp.

| Claim from the lecture | Value |
| --- | --- |
| Growth in model size over about four years | A factor of roughly 5,000, from a slide figure |
| Working threshold between small and large | About 7B parameters |
| Models named as large on the slide | PaLM 540B, OPT 175B, BLOOM 176B, Gemini-Ultra 1.56T, GPT-4 1.76T |

> [!WARNING]
> **Two of those numbers are rumours**
>
> The slide itself disclaims them: parameter counts for API-only models such as GPT-4 and Gemini-Ultra are not published, and the figures are what circulated on the web. The lecture says the same thing in speech, tracing 1.76T to "the Twitter universe". Do not cite them as specifications.

> [!NOTE]
> **Added context**
>
> Parameter count is a rough proxy, and the course itself shows why. Mixture of experts activates a fraction of its parameters per token, quantisation changes how much memory a model needs without changing its parameter count, and distillation moves capability into fewer parameters. So "large" tracks a moment in hardware and training budgets more than a property of the model. The 7B line is a convention, not a definition; Scaling laws are what relate size to capability.

## 11. Where LLMs sit in AI

```mermaid
flowchart TB
    AI["Artificial intelligence"] --> RB["Rule-based methods,<br/>planning, search"]
    AI --> ML["Machine learning"]
    ML --> DL["Deep learning"]
    DL --> LLM["Large language models<br/>(text generation)"]
    DL --> MM["Large multimodal models<br/>(images, video)"]
```

The nesting is the point: AI is the widest circle and includes methods that learn nothing from data, such as rule-based systems and planning. Machine learning is the part that learns rules from data. Deep learning is the part of machine learning built from many-layered networks. LLMs sit inside deep learning, and are generative models for text specifically, with multimodal relatives that generate other media.

## 12. How the field got here

He tells the history in two passes, and the first pass is the older one, from chatbots to the Transformer.

| Milestone | Date as he gives it | Why it matters |
| --- | --- | --- |
| ELIZA, MIT | 1960s | First chatbot, purely rule-based, no learning |
| Perceptron | 1960s | The first trainable classifier, and the start of the neural story |
| Minsky's critique that a perceptron cannot do XOR | After the perceptron | He credits it with stalling neural work for years |
| Multilayer perceptron and backpropagation | Around the 1980s | Made non-linear classification learnable |
| LSTM | Mid 1990s | A recurrent network that could hold information over longer spans |
| GPUs from Nvidia | Around 2000 | The hardware that later made scale affordable |
| IBM Watson wins Jeopardy | Early to mid 2000s in his telling | Rule-heavy question answering beating a human champion |
| Facebook AI Research, Google Brain | Late 2000s to mid 2010s in his telling | Industry labs take over the research |
| TPUs | Mid 2010s in his telling | Google builds its own accelerator |
| SQuAD | 2016 to 2017 | A benchmark that made reading comprehension measurable |
| Transformer | 2017 | "Attention is all you need", the architecture everything after builds on |

> [!WARNING]
> **Several of those dates are off**
>
> The perceptron is 1958 and the XOR critique is the 1969 book Perceptrons. The LSTM paper is 1997. Watson's Jeopardy matches aired in February 2011. FAIR was founded in 2013. Google Brain dates from 2011. The TPU was announced in May 2016. Section 17 has the sources and the corrected values. The sequence he is teaching, from rules to learning to scale, survives the corrections; the years do not.

The second pass is the model race, and it is easier to keep straight as a table than as a story.

| Year | Model | What changed |
| --- | --- | --- |
| 2018 | ELMo | Contextual word vectors, about 90 million parameters in his telling |
| 2018 | GPT-1 | 117M parameters, decoder-only, generative pre-training |
| 2018 | BERT | Encoder-only, masked language modelling, state of the art on 11 tasks |
| 2018 to 2019 | DistilBERT, TinyBERT, MobileBERT | The reaction: make BERT smaller |
| 2019 | GPT-2 | 1.5B parameters, a 13x jump, context 512 to 1024 tokens, gains across tasks with no architecture change |
| 2019 | T5 | Encoder-decoder, every task rewritten as text to text |
| 2019 | RoBERTa, XLM | BERT was undertrained; and cross-lingual pretraining for 100 languages |
| 2020 | GPT-3 | 175B parameters, in-context learning, and OpenAI stops disclosing details |
| 2021 | Megatron-Turing NLG | 530B, Microsoft with Nvidia |
| 2022 | PaLM | 540B, and Google stops open-sourcing too |
| 2022 | OPT | 125M to 175B, released openly by Meta |
| 2022 | ChatGPT | 30 November 2022, the moment the public noticed |
| 2023 | Bard, LLaMA, Claude, GPT-4, Mistral-7B, Grok, Gemini | A release every few weeks, from Google, Meta, Anthropic, OpenAI, Mistral, xAI and Google again |
| 2024 | Gemini update, GPT-4o mini, Llama 3, Mistral code models | Six months into the year, already more releases |

## 13. Encoder, decoder, and the race that followed

The Transformer has two halves, an encoder and a decoder. The split explains almost everything in the history above.

```mermaid
flowchart TB
    T["Transformer, 2017<br/>encoder and decoder"] --> ENC["Encoder-only<br/>BERT, RoBERTa, XLM,<br/>DistilBERT, TinyBERT"]
    T --> DEC["Decoder-only<br/>GPT-1, GPT-2, GPT-3,<br/>OPT, LLaMA, Mistral"]
    T --> ED["Encoder-decoder<br/>T5"]
```

| Family | Examples from the lecture | How it is trained | What it is for |
| --- | --- | --- | --- |
| Encoder-only model | BERT and its small variants, RoBERTa, XLM | Masked language modelling: hide tokens and predict them from both sides | Representations for understanding tasks, classification, cross-lingual transfer |
| Decoder-only model | GPT-1 to GPT-3, OPT, LLaMA, Mistral | Next-token prediction on a large corpus | Generation, and, unexpectedly, everything else through prompting |
| Encoder-decoder model | T5 | Text in, text out, with the input encoded and the output decoded | Any task rewritten as text to text |

The lecture's account of the race is a story about which half each lab bet on. Google built the Transformer for translation and then used the encoder half, which produced BERT and its smaller descendants. OpenAI worked only on the decoder half, which produced the GPT line. Google answered with T5 and the text-to-text framing. Meta, having watched OpenAI pull ahead, went the other way on openness: OPT was released at every size from 125M to 175B, on the theory that open models would let smaller companies adopt and extend them.

> [!NOTE]
> **Added context**
>
> The lecture does not say why the decoder-only bet won, and it is the question the rest of the course answers. The short version, which the later modules build out: a decoder trained to predict the next token can be prompted rather than retrained, so one model covers many tasks, and it is the shape that scales most simply. Module 3 on learnability is where that argument is made properly.

## 14. Why this course exists

His answer has two halves. The first is that scaling produces behaviour that smaller models do not show, so the scale change is a change in kind and needs its own treatment. The second is that these models are now deployed, which makes their failure modes everyone's problem.

> [!NOTE]
> **Definition — Emergence**
>
> Behaviour that appears when a model is scaled up and is not present at smaller sizes. The lecture's example is In-context learning: a pretrained model that can be steered to a new task by a prompt with a few examples, without any change to its weights.

> [!NOTE]
> **Added context**
>
> In-context learning is surprising because nothing in the training objective asks for it. The model is trained only to predict the next token; that it can also read examples inside its context and continue the pattern is a side effect of scale, which is why he calls it emergent. The lecture is careful to say nobody has a clean explanation of how it works, especially for chain-of-thought and tree-of-thought prompting.

Where the models are already used, from the slide:

| Setting | Example |
| --- | --- |
| Web search | Google Search, using BERT |
| Content moderation | Facebook, using XLM |
| Cloud services | Microsoft's Azure OpenAI Service, using GPT-3, 3.5 and 4 |
| Research | Sentiment classification, question answering, summarisation, machine translation |

The risks, which become Module 5:

| Risk | What it looks like |
| --- | --- |
| Reliability and disinformation | Hallucination: fluent output that is not true. He calls it a serious problem for high-stakes use such as healthcare |
| Social bias | Performance gaps across demographic groups, and predictions that reinforce stereotypes; the slide's example is P(He is a doctor) greater than P(She is a doctor) |
| Toxicity | Hateful or offensive output, traced to unfiltered training data from the open web |
| Security | Anyone can publish text that enters a training corpus, which makes data poisoning possible |

On security he adds a reason to understand the internals: if you know how the model works, you know where an attacker can push and how a small push becomes a wrong answer.

## 15. How to work in this course

- Experiment with the models. Hugging Face makes it practical.
- Small models such as GPT-2 run on Colab or Kaggle; a 7B model runs with quantisation.
- Hundreds of papers appear every day, and they contradict each other: top layers matter, bottom layers matter, fine-tune, pretrain more. His rule of thumb is to believe no hypothesis until your own experiment reproduces it.

That rule of thumb is also the honest description of the field at the time of the lecture, and it explains why the course runs on papers and discussion.

## 16. Revision checklist

Written from the lecture, not by him. If you can do these, the lecture has landed.

- [ ] Name the five modules, and for each one give the question it answers.
- [ ] Reproduce the marks split, and say which component carries the most weight.
- [ ] State the project deliverables and their weights, and the group size rule.
- [ ] Say what the course bans on assignments, and what it allows (discussion with attribution).
- [ ] List the mandatory and desirable prerequisites, and the three things the course will not teach.
- [ ] Define a language model in one sentence, and explain what the vocabulary and the context are.
- [ ] Write the chain rule for a sequence of four tokens and read one term aloud in words.
- [ ] Explain why generation is next-token prediction in a loop.
- [ ] Say what "large" refers to, and why the 7B line is a convention rather than a definition.
- [ ] Place an LLM inside AI, machine learning and deep learning.
- [ ] Give the encoder-only, decoder-only and encoder-decoder families with one model each.
- [ ] Give the lecture's two reasons for studying LLMs, and one risk from each of the four risk categories.

## 17. Points to verify before citing them

> [!WARNING]
> **Dates, rumours and internal conflicts**
>
> - The pre-Transformer timeline in section 12 is wrong in several places: LSTM (1997, not 1995-96), Watson's Jeopardy win (February 2011, not the mid 2000s), FAIR (2013, not 2007), Google Brain (2011), TPU (announced May 2016). The lecture is telling a story, not dating artefacts.
> - The rumoured parameter counts for GPT-4 (1.76T) and Gemini-Ultra (1.56T) are disclaimed on the slide itself. Do not cite them.
> - The audio says GPT-2 has "1.5 million" parameters and a "1,24" token context; the slides say 1.5B and 1,024.
> - The room is II-301 on the slides and Bharti-301 on the course site.

- [ ] **LSTM date.** He says 1995 or 1996. The paper is Hochreiter and Schmidhuber, "Long Short-Term Memory", Neural Computation 9(8), 1997.
- [ ] **IBM Watson's Jeopardy win.** He places it around 2000 and 2005-06. The matches aired in February 2011. IBM's own history page dates it there.
- [ ] **FAIR's founding.** He says 2007. Meta dates FAIR to 2013 and marked its ten-year anniversary in November 2023.
- [ ] **Google Brain and the TPU.** He places both in 2014-15. Google Brain dates from 2011; the TPU was announced in May 2016.
- [ ] **Perceptron and XOR.** The perceptron is Rosenblatt, 1958. The XOR limitation is the 1969 book Perceptrons by Minsky and Papert, which is later than "the 1960s" implies. The claim that this book single-handedly stalled neural research for a decade is contested in the histories of the field, so treat it as the lecture's framing.
- [ ] **GPT-2's size.** The audio says 1.5 million parameters. It is 1.5 billion, which the slide states and which the 13x jump from GPT-1's 117M confirms.
- [ ] **ELMo's size.** The audio wobbles between 90 million and 1 billion. The original ELMo is 93.6M; do not cite the audio.
- [ ] **T5's size.** He calls it "a billion size model". T5 was released in several sizes, with the largest at 11B. Name the variant if the number matters.
- [ ] **GPT-4 and Gemini-Ultra parameter counts.** Rumoured, not published, and flagged as rumoured on the slide.
- [ ] **The 5,000x growth figure.** It comes from an image on the slide, credited to a magazine article, and was not computed in the lecture. If you need the number, go to the source or compute it from published model sizes.
- [ ] **The 7B line between small and large.** His working convention for the moment, not a definition, and he says so.
- [ ] **The quiz weighting.** The slide says Quiz (2): 10%, and the marks add to 100, so 10% is the total for both. The audio sounds like "10, 10 marks". Cite the slide.
- [ ] **The precursor NLP course code.** The slide writes ELL884 and links `sites.google.com/view/ell881`; the course site lists the precursor without a code. Verify with the instructor before citing a course number.
- [ ] **Gemini as a unification of BERT.** He describes Google merging its BERT-line models into Gemini in December 2023. Gemini is a new multimodal family, not a merge of BERT variants; the framing is loose.
- [ ] **LLaMA and OPT as "open source".** Both were released under research or community licences with usage restrictions, not under an open-source licence. Say "openly released" unless you have checked the licence.
- [ ] **The RoBERTa rejection anecdote.** His recollection that the paper was rejected several times and accepted only in 2022 or 2023 is an anecdote. RoBERTa was rejected at ICLR 2020 according to public reports; check before repeating.
- [ ] **The room.** II-301 on the slide, Bharti-301 on the course site. The site is the later document, but neither is a timetable; check the current one.
- [ ] **The 2024 Gemini release.** The captions garble the model name. It is a Gemini update in the first half of 2024; do not name a version from the audio alone.
- [ ] **The parameter-efficient fine-tuning methods.** The captions render the second method name unclearly after LoRA. The slide says only "Distillation and PEFT", so name methods from the later lecture, not from this one.

## 18. What to read or watch next

- Next is [Lecture 02](02-introduction-to-nlp.md), the NLP refresher this lecture promises.
- The books, venues and archives worth following are in the resources table in section 8, together with this lecture's suggested paper.

## 19. Source and caveats

- Captions came from YouTube's auto-generated English track and contain recognition errors, mostly in names: the instructor's name, "Sourish Dasgupta" as "R Sor from dict", "Gaurav" as "gorab", "Anwoy" as "onno", "Colin Raffel" as "colen rafle", and several model names. Names and figures that disagreed with the slides are flagged in section 17 rather than silently corrected.
- Several slides were shown without being read aloud. Where a slide's point is not in the audio, the notes take it from the slide and say so, as with the growth chart in section 10.
- Logistics that the lecture does not mention, such as office hours and the submission portal, come from the course site and are labelled as coming from there.

## Change log

| Date | Change |
| --- | --- |
| 17 December 2026 | File created from the lecture recording and the official slides. |
