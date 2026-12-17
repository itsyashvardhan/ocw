---
title: "Lecture 02: Introduction to Natural Language Processing"
course: "ELL881 / AIL821: Large Language Models, Introduction and Recent Advances, Semester I 2024-25"
lecture_number: 2
lecturer: "Prof. Tanmoy Chakraborty"
date: 2024-07-24
source_url: "https://www.youtube.com/watch?v=oVmwxtCoUJw"
slides_url: "https://lcs2-iitd.github.io/ELL881-AIL821-2401/static_files/presentations/2.pdf"
tags:
  - ELL881
  - AIL821
  - lecture-notes
  - module-basics
  - nlp
  - ambiguity
  - tokenization
  - morphology
  - syntax
  - semantics
  - pragmatics
  - discourse
  - distributional-semantics
  - nlp-tasks
---

# Lecture 02: Introduction to Natural Language Processing

## Contents

- [Course context](#how-this-doc-works)
- [Lecture 02 overview](#lecture-02-introduction-to-natural-language-processing)
- [Ambiguity and other challenges](#4-why-nlp-is-hard-ambiguity-in-every-direction)
- [NLP layers](#7-the-layers-bottom-to-top)
- [Morphology and syntax](#10-morphology)
- [Semantics, pragmatics, and discourse](#12-semantics)
- [Task zoo](#15-the-task-zoo)
- [Revision checklist](#16-revision-checklist-for-this-lecture)
- [Numbers to remember](#17-numbers-and-facts-worth-memorising)
- [Citation checks](#18-points-to-verify-before-citing-them)
- [Sources and caveats](#20-source-and-caveats-for-this-section)

## How this doc works

| Item | Value |
| --- | --- |
| Series | Large Language Models (YouTube playlist, LCS2 / IIT Delhi, 44 videos) |
| Course | ELL881 / AIL821, Semester I 2024-25 |
| Convenor | Prof. Tanmoy Chakraborty (LCS2, IIT Delhi) |
| Course site | https://lcs2-iitd.github.io/ELL881-AIL821-2401/ |
| Structure | Five modules: Basics, Architecture, Learnability, User Acceptability, Ethics and Miscellaneous |
| Source per section | Lecture audio (auto-captions) cross-checked against the official slide deck for that lecture |
| What a section holds | The argument in order, every term defined, numbers and worked examples, and the claims worth looking up |

## Lecture 02: Introduction to Natural Language Processing

Length: 58 min (3,494 s). Position: 2nd of 44, first module (Basics). Recorded: 24 July 2024.

### The one-paragraph version

NLP is hard because language is ambiguous at every level, and each level of ambiguity needs a different kind of analysis to resolve. He walks up the stack: tokens, morphology, syntax, semantics, pragmatics, discourse. Morphology and syntax work on surface form; from semantics upward the analysis has to connect language to the world. Then he lists the tasks the rest of the course will use to measure whether any of it works. The lecture is deliberately a survey. Its value is the vocabulary and the failure taxonomy, not any algorithm.

### 1. Where the lecture sits, and what he expects

- Second lecture of the course, first on NLP proper. He says covering NLP in an hour is impossible, so this is a very high level overview.
- He strongly recommends working through a full NLP course in parallel. Students who took his NLP course the previous semester are fine; everyone else should pick up an online one.
- Course framing for later: five modules (Basics, Architecture, Learnability, User Acceptability, Ethics and Miscellaneous). Basics covers intro, NLP, language models, word embeddings, neural LMs.

### 2. Opening: Llama 3.1, and why it opens the lecture

He starts with news, because the course is about a moving target. Llama 3.1 had been released the previous day, 23 July 2024. Numbers from the slide deck:

- Three sizes: 8B, 70B, 405B. The 405B was the largest Llama released at that point.
- 405B trained on 15.6T tokens, with an 8K context window.
- Trained on up to 16K H100 GPUs.
- Model size in memory: about 820 GB.
- Reported comparable to Claude 3.5 Sonnet and GPT-4o on common code generation benchmarks.
- Open source in licence, not in practice: you need roughly 820 GB of memory to hold the 405B. On a normal machine you use the 8B, which he says is already better than Llama 3.

Why it matters downstream: parameters, tokens and GPU count are the axis the course moves along, and the gap between what is released and what you can run is the reason the later lectures on quantisation, pruning and PEFT exist.

### 3. Definitions to be able to state exactly

| Term | Definition as given |
| --- | --- |
| Language | A medium of communication. |
| Natural language | Any language that has evolved naturally in humans through use and repetition, without conscious planning or pre-meditation. |
| Artificial language | A language whose grammar was designed first and the language built on it (Python, C++). Natural languages evolved first and grammar was described afterwards. |
| NLP | A field of computer science, artificial intelligence and computational linguistics concerned with the interactions between computers and human (natural) languages. |
| Turing test | Two rooms. Room 1 holds human C. Room 2 holds computer A and human B. C reads responses from room 2 and decides whether a machine or a human produced them. If C identifies the machine correctly, A fails the test. If C cannot, A passes. |

- He places NLP at the intersection of computer science, AI and computational linguistics in a Venn diagram, and notes the placement is contested.
- Lineage: Turing for the 1950 paper Computing Machinery and Intelligence and the imitation game. Chomsky as father of modern linguistics: 1957, Syntactic Structures, universal grammar as a rule-based system of syntactic structures. Chomsky normal form returns later, in parsing.

### 4. Why NLP is hard: ambiguity, in every direction

This is the spine of the lecture. Each example shows a different kind of ambiguity, and each kind needs a different layer of analysis to resolve.

- A headline that is not a typo. A Times of India headline rendered as Donald Trump's death reads as an error until you notice trump is being used as a verb meaning to surpass or beat. Case and part of speech carry the meaning.
- Literal against intended meaning. Virat Kohli was on fire last night. He totally destroyed the other team. Nobody was on fire. Resolving it needs world knowledge and pragmatics, not syntax.
- Ambiguity is not only linguistic. The duck/rabbit figure. His point: ambiguity is present in every dimension, so it is a poor excuse to treat it as a quirk of English.
- [[Attachment ambiguity|Attachment ambiguity]], where syntax alone cannot decide. I saw a girl with a telescope. Who has the telescope? Same words, two parse trees. Control examples: I saw a girl with a bicycle (the girl has it) and I saw a bus with a telescope (I have it). Syntax is identical in all three; only semantics and plausibility break the tie.
- [[Lexical ambiguity|Lexical ambiguity]]. Mary had a little lamb. Mary carried a lamb to a farm or home, or Mary ate lamb. One verb, two senses.
- [[Pragmatic ambiguity|Pragmatic ambiguity]] across languages. The Hindi sentence Mujhe aapko mithai khilani padegi can mean I have to feed you sweets, or you have to feed me sweets. Tone, gesture and situation decide, not the words.
- Same surface structure, different roles. I ate rice with spoon (spoon is the instrument), I ate rice with curd (curd is the accompaniment), I ate rice with Rahul (Rahul is the co-agent). Three readings, identical syntax.
- Punctuation. Let's eat Grandma against Let's eat, Grandma. And A woman without her man is nothing against A woman: without her, man is nothing. One comma, opposite meanings.
- The buffalo sentence. Eight repetitions of buffalo form a valid English sentence. Three senses: the animal (plural also buffalo), Buffalo the place, and to buffalo meaning to bully. Read as: buffalo from Buffalo, whom other buffalo from Buffalo bully, themselves bully buffalo from Buffalo. The slide calls Buffalo an American state; it is a city in New York, which does not change how the sentence works.

```mermaid
flowchart TB
    A["Ambiguity"] --> L["Lexical<br/>Mary had a little lamb<br/>carried, or ate"]
    A --> S["Syntactic<br/>I saw a girl with a telescope<br/>who has it"]
    A --> R["Semantic roles<br/>I ate rice with spoon, curd, Rahul<br/>instrument, accompaniment, co-agent"]
    A --> P["Pragmatic<br/>Mujhe aapko mithai khilani padegi<br/>who feeds whom"]
```

Takeaway to hold: ambiguity is not one problem. [[Lexical ambiguity|Lexical]], [[Syntactic ambiguity|syntactic]], [[Semantic ambiguity|semantic]] and [[Pragmatic ambiguity|pragmatic]] ambiguity are different failures with different fixes, and a system that resolves one does not automatically resolve the others.

### 5. Six other reasons natural language understanding is hard

Each of these breaks a naive pipeline in a different place. Learn them as a list of failure modes, because later lectures come back to each one.

- Non-standard English. Social media spelling: Were SOO PROUD, U taught us 2, hashtags such as #neversaynever. These are not ungrammatical, but they are in no dictionary. Normalisation becomes its own task.
- Segmentation. the New York-New Haven Railroad. Splitting on spaces gives the wrong units. Hyphens, abbreviations and multi-word names need their own rules.
- Multiword expressions and idioms. hot dog, dark horse, get cold feet, lose face, throw in the towel, phrasal verbs, and Hindi echo words such as khana-wana. Surface meaning is not the meaning, so compositional semantics fails.
- Neologisms. unfriend, retweet, bromance. Not in the dictionary, and the productive morphology (un-, re-) is doing real work.
- Tricky entity names. A Bug's Life is a film, Let It Be is a song, for gene is a gene name. The same words elsewhere are ordinary tokens, so the system has to decide when a span is one entity.
- World knowledge. Mary and Juhi are sisters against Mary and Juhi are mothers. Nothing in the string supplies the missing facts. He tells an anecdote about a parser trained on a Stanford corpus, around 2014-15, that could not link Michelle Obama to Barack Obama and returned the wrong relation; the audio garbles the name it returned, so treat that specific output as unverified.

### 6. Two halves of the field

- Natural Language Understanding (NLU): analysis. Syntax, POS tagging, parsing, and everything above.
- Natural Language Generation (NLG): production. Generating sentences and tokens. Chatbots sit here.

Sorting rule for the rest of the course: when a lecture is about understanding, ask what representation is being built. When it is about generation, ask what is being scored.

### 7. The layers, bottom to top

His framing: understanding meaning is not one task but a series of incremental tasks, and NLP happens in layers. Complexity and difficulty rise as you go up.

```mermaid
flowchart BT
    subgraph SURFACE["Works on surface form"]
        M["Morphology<br/>stems, roots, affixes"]
        S["Syntax<br/>POS tagging, chunking, parsing"]
    end
    subgraph WORLD["Connects language to the world"]
        Sem["Semantics<br/>word and sentence meaning"]
        P["Pragmatics<br/>context and intention"]
        D["Discourse<br/>sequences of sentences"]
    end
    M --> S --> Sem --> P --> D
```

| Layer | Deals with | Sub-steps |
| --- | --- | --- |
| Morphology | Internal structure of words: stems, roots, prefixes, suffixes, infixes | Morphological analysis, stemming, lemmatisation |
| Syntax | How words combine into grammatical sentences | POS tagging, chunking, parsing |
| Semantics | Meaning of words, and of the phrases and sentences they form | Decompositional, ontological, distributional |
| Pragmatics | Context and speaker intention | Speech acts, implicature |
| Discourse | Sequences of sentences, multi-party discussion | Reference across sentences, coherence |

> [!key] Surface form against world knowledge
> Morphology and syntax operate on surface form; semantics and pragmatics are the glue that connects language to the real world.

### 8. The NLP Trinity

His picture of the field as a three-dimensional space: one axis is language (Hindi, Marathi, English, French, and so on), one is task (POS tagging, chunking, parsing, morphology, semantic role labelling), one is algorithm or model (CRF, HMM, maximum entropy Markov model, deep neural networks, language models). Any NLP result is a point in that space, and the course moves along the model axis toward language models. Useful for placing a paper quickly: which language, which task, which model.

### 9. Words, tokens, tokenization

- Word: the smallest sequence of phonemes of a spoken language that can be uttered in isolation.
- Word segmentation / tokenization: breaking a string of characters into a sequence of words.
- Token: the smallest sequence of graphemes delimited by some predefined characters (space, comma, full stop).

He spends real time on why space-splitting is not tokenization. The examples:

- Ram, Shyam, and Mohan are playing. Splitting on space and punctuation works.
- 21,53,010 COVID cases in India. Naive splitting gives 21, comma, 53, comma, 010. The number is one token, and the grouping is Indian digit grouping, one more convention to know.
- A URL, https://www.abc.com. Treating the full stop as a delimiter destroys it.
- A hashtag, #GreatDayEver. No internal space, so a convention has to decide the split into Great, Day, Ever.

He flags that in the LLM half of the course tokenization becomes a first-class topic (word-piece, BPE, sentence-piece), and that you should not assume the tokenizer is trivial. It is the first place where a modelling choice changes what the model can see.

### 10. Morphology

- Definition: the study of words, how they are formed, and their relationship to other words in the same language. It analyses the structure of words and parts of words: stems, root words, prefixes, suffixes.
- Morpheme: the smallest linguistic unit that has semantic meaning.
- Morphology gives word formation rules from a root word, and returns the stem plus the affixes.

Worked example worth reproducing: independently decomposes as independent + ly, then in + dependent + ly, then in + depend + ent + ly, then in + de + pend + ent + ly, where pend is a verb meaning to remain undecided or unsettled. Also dogs = dog + s (plural), going = go + ing (present participle).

How it is done: finite-state automata with a set of rules that split a surface word into morphemes.

> [!exam] [[Stemming|Stemming]] against [[Lemmatisation|lemmatisation]] (examinable; he poses it as a question and answers it).

| Method | What it gives you, and what it costs |
| --- | --- |
| Stemming | A root that may not be a dictionary word. Needs no dictionary, so it is fast. Mostly guarantees that two surface words from the same lemma map to the same stem, which is what you need for matching. |
| Lemmatisation | A root that is always a dictionary word. Needs a dictionary, which changes over time, so it is slower. You get the correct lemma, at the cost of that lookup. |

His answer to why stemming still exists when lemmatisation is more correct: speed, and independence from a dictionary that keeps changing.

Morphological typology: English and Chinese are morphologically poor; Hindi, Turkish and Hungarian are morphologically rich. His Hindi example: I will go, you will go, he will go, she will go share one shape in English, but in Hindi the verb carries person and gender agreement, so one English pattern maps to several Hindi forms. He admits he does not fully follow the gender agreement himself, which is fair warning to check this against a grammar rather than infer it.

### 11. Syntax

Definition: syntax concerns the way words can be combined to form grammatical sentences. Three steps, in order.

Step 1, POS tagging. The grammatical class of a word. He ate an apple. tags as PRP VBD DT NN, where PRP is personal pronoun, VBD verb past tense, DT determiner, NN noun singular or mass, TO to, IN preposition. Sizes to remember: 45 tags in the Penn Treebank tagset, 146 tags in C7.

Why a dictionary lookup fails: He went to the park in a car uses park as a noun, They went to park the car in the shed uses park as a verb. Same word, different tag, and only context decides. That is POS disambiguation.

Step 2, chunking. Identification of non-recursive phrases (noun, verb, prepositional). He went to the Indian city Mumbai gives [NP He] [VP went] [PP to] [NP the Indian city Mumbai]. The hard one: Mumbai green lights women icons on traffic signals earns global praise gives [NP Mumbai green lights women icons] [PP on] [NP traffic signals] [VP earns] [NP global praise]. Note how much world knowledge the noun phrase boundary needs.

Step 3, parsing. Validate the grammatical structure and build a parse tree. With vocabulary [the, mango, he, eats], He eats a mango is grammatical and He mango eats a is not, though both contain the same words. Tree: S splits into NP and VP; NP splits into PRP, or NN, or DT NP; VP splits into VBZ NP.

The formalism: every language has a grammar G = &lt;V, T, P, S&gt;, where V is the set of non-terminals, T the terminals, P the productions, S the start symbol. For the example: S → NP VP, NP → PRP | NN | DT NP, VP → VBZ NP, PRP → He, VBZ → eats, DT → a, NN → mango.

How parsing resolves the earlier ambiguity: I saw a girl with a telescope has two trees. In one the prepositional phrase attaches to the verb phrase, so I had the telescope; in the other it attaches inside the noun phrase, so the girl had it. Same POS sequence, different bracketing, different meaning. This is the mechanism behind the attachment ambiguity in section 4, and the cleanest example in the lecture of syntax and semantics together doing what neither does alone.

### 12. Semantics

Definition: semantics is concerned with the meaning of words and how to combine words into meaningful phrases and sentences. With pragmatics, it is the glue that connects language to the real world.

Three approaches. Know all three and what each costs.

(a) Decompositional. What the components of meaning inside a word are. His example uses three features, human, female, adult, over four entities: boy is +human, -female, -adult; girl is +human, +female, -adult; man is +human, -female, +adult; woman is +human, +female, +adult. Meaning is a feature vector.

(b) Ontological. The meaning of a word is its relationship to other words. The example is [[WordNet]]: tokens connected by relations, in the shape of an entity-relationship diagram. Relations include is-a, has-part, same-as and opposite-to; the relation types are synonym, antonym, hypernym and hyponym, meronym and holonym. Chain: self-propelled vehicle is-a wheeled vehicle, motor vehicle is-a self-propelled vehicle, tractor is-a self-propelled vehicle, and car has-part car window. Mechanically you look the token up, take its neighbours, and compare two tokens by how much their neighbour sets overlap.

The cost, and why the third approach exists: building an ontology is heavy manual labour, and new words arrive faster than any ontology can be extended, so a complete ontology is not achievable.

(c) [[Distributional semantics|Distributional]]. The meaning of a word comes from the contexts it appears in; meanings can be derived from distributional properties across large corpora. This is the premise behind word2vec, GloVe and every modern embedding, and he says next week's lecture takes it up.

Mechanism, in the order he builds it:

- Build a co-occurrence matrix. Rows are unique tokens, columns are unique tokens (ideally square), and a cell holds the number of times the two words co-occur.
- Co-occurrence is counted with a sliding window over the corpus. His example window is 10 words, moved one word at a time.
- Read the matrix: dog and cat co-occur with pet, owner and run, and not with bark, yet they are still similar because they share most of their contexts. Dog and car rarely co-occur outside owner.
- Each row is the vector for that token. Similarity between two tokens is the similarity between their row vectors, by [[Cosine similarity|cosine similarity]] or dot product.

```mermaid
flowchart LR
    C["Corpus"] --> W["Sliding window<br/>10 words in his example"]
    W --> M["Co-occurrence matrix<br/>rows and columns are tokens"]
    M --> V["Each row is one token's vector"]
    V --> Sim["Compare rows:<br/>cosine similarity or dot product"]
```

He is explicit that this simple version has problems, deferred to the word embedding lecture. The sentence to keep: distributional semantics replaces hand-built meaning with counting, and every embedding later in the course is a compression of that count matrix.

### 13. Pragmatics

> [!definition] Pragmatics (he quotes Thomas, 1995)
> The negotiation of meaning between speaker and listener; it considers the context of the utterance and the intention of the user. He says he likes the phrase and uses it twice.
- Context example. An employee arrives late. The utterance is Do you know what time it is? Literal meaning: are you aware of the current time, answered with the time. Pragmatic meaning: why are you late, answered with the reason.
- Intention example. Can you pass the water bottle? Literal: are you able to, answered yes I can, which is the wrong answer. Pragmatic: pass it, answered by passing it.
- He calls this the hardest part of NLP and says it is really about dialogue.

### 14. Discourse

- Definition: processing of a sequence of sentences.
- Example: Mother said to John: Go to school. It is open today. Are you planning to bunk? Father will be very angry. Answering what is open, bunk what, and why the father will be angry all need the sequence, not any one sentence.
- Modern illustration: ask a chat model what is NLP after a thread about quantum theory and it answers from the wrong context. He reports this from his own session the previous day. The point is that discourse state is carried implicitly and can silently mislead.
- Aside worth knowing: a search for NLP turns up 13 or 14 different expansions of the acronym, so precision about which NLP you mean is not pedantry.

### 15. The task zoo

These are the [[NLP task zoo|tasks in the NLP task zoo]] the rest of the course uses to evaluate models. For each, know the input, the output and one example; that is what makes a benchmark question answerable.

Semantic Role Labelling (SRL). In: a sentence plus a set of roles. Out: the role of each argument with respect to the predicate. Example: John drove Mary from Delhi to Pune in his car gives Agent John, Patient Mary, Source Delhi, Destination Pune, Instrument car. Ram hit Shyam with a hockey stick yesterday gives Agent, Patient, Instrument, Time.

Textual Entailment (TE). In: two sentences. Out: whether the first entails the second under an ordinary interpretation. From Ram hit Shyam with a hockey stick yesterday: Shyam got hurt is positive entailment, Shyam did not get hurt is negative, Shyam got his first goal is non-entailment.

Co-reference resolution. In: a document. Out: which phrases refer to the same entity. Example: John shows Bob his Toyota yesterday. It's similar to the one I bought five years ago. That was really nice, but he likes this one even better. His, it, that, he and this one are all unresolved.

Named Entity Recognition (NER). In: text. Out: spans with entity types. Example: India Location, Sundar Pichai Person, Google and Alphabet Organization.

Relation extraction. In: text with entities. Out: relations between them. Example: CEO(Sundar Pichai, Google), CEO(Sundar Pichai, Alphabet), Born-at(Sundar Pichai, India), ParentOrg(Alphabet, Google).

Information extraction, as a whole. In: documents. Out: structured facts. Example: Gmail reading a hotel booking confirmation and putting the stay in your calendar.

Word Sense Disambiguation (WSD). In: a word in context. Out: the sense. Example: The fisherman went to the bank, financial or river, settled by to withdraw money against to fish. Also apple.

Sentiment analysis. In: a sentence. Out: positive, negative or neutral. Polarity is not in the words: Campus has deadly snakes is negative but Shane Warne is a deadly spinner is positive; The food was cheap is positive but the cheap service is negative; My neighbours are home and it's good to wake up at 3am is sarcasm.

Emotion detection. In: an utterance. Out: an emotion label. Six basic emotion tags, such as happy and sad.

Machine translation. In: a sentence in L1. Out: a sentence in L2 preserving adequacy and fluency. The oldest task in the field: work around 1960-65 on English and Russian, with 65 or 70 odd sentences and hand-written rules, convinced people it was solved. It is still open. Two failure examples he shows: She is a doctor translated to Hindi and back becomes He is a doctor, a gender stereotype baked into the model; and a sign that renders as eating carpet strictly prohibited.

Summarization. In: a document. Out: shorter text preserving the semantics. Three types: extractive (pick and copy the important sentences), abstractive (pick the important content and rephrase it), aspect-based (summarise only with respect to a given aspect, such as battery life in phone reviews). Also extreme or TLDR summaries, and multimodal summarization.

Question answering. In: a question plus a repository. Out: an answer. Factoid: Who is the author of Wings of Fire? A.P.J. Abdul Kalam. List: What are the islands in India? Andaman, Nicobar, Labyrinth, Barren. Descriptive: What is the greenhouse effect? He notes that factoid and list answers are easy to evaluate and descriptive answers are hard to evaluate, which is the real problem with the benchmark.

Dialog systems and chatbots. In: a turn plus history. Out: a turn. ChatGPT is the example. The course will show how LLMs solve these tasks.

### 16. Revision checklist for this lecture

Written by me from the lecture, not by him. If you can do these, the lecture has landed.

- Given a sentence, name which layer the difficulty sits at: lexical, syntactic, semantic, pragmatic or discourse.
- Given two readings of an ambiguous sentence, say what disambiguates them, and say why syntax alone cannot.
- Draw the two parse trees for I saw a girl with a telescope and state the meaning difference.
- Explain why a word-to-tag dictionary cannot do POS tagging, with the park example.
- State the grammar tuple G = &lt;V, T, P, S&gt; and write a small production set.
- Define stemming and lemmatisation, and give the tradeoff that keeps stemming alive.
- Give the three approaches to semantics, and the argument that makes distributional the survivor.
- Define pragmatics with the late-employee example, and discourse with the mother-and-John example.
- Name each task in section 15 with its input and output, and one example where surface words mislead.

### 17. Numbers and facts worth memorising

| Item | Value as taught |
| --- | --- |
| Llama 3.1 sizes | 8B, 70B, 405B |
| Llama 3.1 405B training data | 15.6T tokens |
| Llama 3.1 context window | 8K tokens |
| Llama 3.1 training hardware | up to 16K H100 GPUs |
| Llama 3.1 405B model size | about 820 GB |
| Llama 3.1 release date | 23 July 2024 |
| Languages in the world | more than 6,000 official languages, dialects uncounted |
| Languages and dialects in India | about 19,000, per the official report he cites (see note in section 18) |
| Penn Treebank tagset | 45 tags |
| C7 tagset | 146 tags |
| Basic emotion tags | 6 |
| Co-occurrence window in his example | 10 words |
| Machine translation first attempts | around 1960-65, 65 or 70 odd sentences, English and Russian |

### 18. Points to verify before citing them

> [!warning] Four flagged errors and uncertainties
>
> - The India language count. He says about 19,000 languages and dialects in India, from an official report. The figure that circulates officially is 19,569 mother tongues in the 2011 Census, and the People's Linguistic Survey of India counted 780 languages. Both numbers are defensible; they count different things. Cite the census figure for mother tongues and say which one you mean.
> - WordNet's origin. He describes it as a consortium project started around 1995-96. WordNet was built at Princeton from 1985 under George Miller, and later versions came out through the 1990s. Worth knowing, because it is the standard citation.
> - Buffalo. The slide says American state. Buffalo is a city in New York state. The sentence is unaffected.
> - The parser anecdote. The audio garbles the name the parser returned for Michelle Obama. The anecdote's point, that world knowledge is missing from the string, stands on the other examples; do not cite the specific output.

- [ ] The India language count. He says about 19,000 languages and dialects in India, from an official report. The figure that circulates officially is 19,569 mother tongues in the 2011 Census, and the People's Linguistic Survey of India counted 780 languages. Both numbers are defensible; they count different things. Cite the census figure for mother tongues and say which one you mean.
- [ ] WordNet's origin. He describes it as a consortium project started around 1995-96. WordNet was built at Princeton from 1985 under George Miller, and later versions came out through the 1990s. Worth knowing, because it is the standard citation.
- [ ] Buffalo. The slide says American state. Buffalo is a city in New York state. The sentence is unaffected.
- [ ] The parser anecdote. The audio garbles the name the parser returned for Michelle Obama. The anecdote's point, that world knowledge is missing from the string, stands on the other examples; do not cite the specific output.
- [ ] Bengali dialect claim. His claim that western and eastern Bangladeshi Bengali speakers may not understand each other is his own account as a Bengali speaker. Treat as anecdote, not as a citation.

### 19. What to read or watch next

- Next lecture in the series: Introduction to Language Models (Lec 3.1).
- Jurafsky and Martin, Speech and Language Processing. He names it directly as the place to learn the algorithms he skips here.
- Word2vec and GloVe, for the distributional semantics section, in the next week's lectures.
- Tokenization: BPE, word-piece, sentence-piece, in the later lecture on tokenization strategies.
- Penn Treebank and C7 tagsets, if you need the tag inventories.
- WordNet, if you want to see an ontology at scale.

### 20. Source and caveats for this section

- Video: LLMs | Introduction to Natural Language Processing | Lec 02, channel LCS2, 58 min. https://www.youtube.com/watch?v=oVmwxtCoUJw
- Slides: Introduction to Natural Language Processing, ELL881 / AIL821, Semester 1 2024-25, Tanmoy Chakraborty. https://lcs2-iitd.github.io/ELL881-AIL821-2401/static_files/presentations/2.pdf
- Content was taken from the auto-generated captions, which contain recognition errors, and cross-checked against the slides. Names and figures that disagreed between the two are flagged above rather than silently corrected.
- Gaps: the captions drop the occasional slide transition, and a few slide-only items are noted without the spoken elaboration. Where he pointed at a figure and did not describe it in words, the notes describe the figure from the slide.
- Nothing in this section was inferred from the video title or description.

## Change log

| Date | Change |
| --- | --- |
| 17 December 2026 | File created from the lecture recording and the official slides. |
