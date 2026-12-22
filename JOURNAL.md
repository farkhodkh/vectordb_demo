## Vector data base

 The vector data dase translates unstructured data into numbers that can be understood in this manner, and then uses these numbers to compare between data points. 
 1. Some important questions to think about are how do computers translate unstructured data? 
 2. And how do we make sure meaning doesn't get lost in this translation from human to machine language?

Here is the main difference between structured and unstructured data, and how it can be difficult for computers to understand the meaning of unstructured data points like images, sentences, and audio files. 

In the unstartured data words or texts in a text document can be read and understood one after the other. Images stored as pixels of colors stacked on top of each other are understood as objects interacting with each other. Audio files, stored as sound intensities and frequencies can be listened to and understood as music or audiobooks, and et cetera. Videos are time evolutions of lots and lots of images that can be understood when played forward in time.

## Drawing color vector data
The start point for color vector is 0,0,0, setting the R, G, and B dimensions to zero. How much red do we need in turquoise? Let's increase the R dimension to 64. How much green do we need? Let's increase the G dimension to 224. And lastly, how much blue do we need in turquoise? Let's increase the B dimension to 208. And to finish things off, we draw an arrow from the origin to this final location of RGB. This is a vector drawn out. It has a direction and a length or magnitude. Let's draw out the rest of the colors as well. See how the vectors for similar colors, violet and magenta are closer together, whereas the vectors for dissimilar colors are farther apart. This is the main idea behind

![alt text](<Color vector DB — 2026-12-20 at 21.37.18.png>)

## Text vector data

We could translate the words dog, wolf, and cat each into a vector of its own. These vectors would be very high dimensional, much more than the 3D we just use for colors early. But if we imagine plotting out these vectors on our grid, we would likely see that the wolf and dog vectors are similar, whereas the cat vector representation is different. We could even take it one step further and measure how far away the dog and wolf vectors are to put a number to how similar the dog is to a wolf. 

![alt text](<Text vector — 2026-12-20 at 21.46.17.png>)

Text (word) vectors are very high dimensional, but if we plot them out on our grid, we would likely see the wolf and dog are similar, whereas the cat is different. There are multiple ways to measure the distance between two vectors. 


1. Euclidean distance L2. This is the shortest distance between two vectors, and can be visualized as the length of the line that connects the head of the two vectors you're comparing. 

![alt text](<Euclidean distance — 2026-12-20 at 21.48.32.png>)

2. Manhattan distance L1. This is the distance measure from one vector to the other if you could only move along the dimensions of your data. 

![alt text](<Manhettan distance — 2026-12-20 at 21.48.46.png>)

3. Cosine distance. This is a measure of how similar the directions of the vectors are, and doesn't care about the length of the vectors. 

![alt text](<Cosine distance — 2026-12-20 at 21.48.51.png>)


This is how vector databases measure the difference between any two data points. And you can do this with any data you can represent as vectors. This same approach works for images, text, videos, audio, and et cetera.

## Weaviate Vector database
This is an open-source vector database (with a core licensed under BSD-3-Clause) that stores objects, metadata, and vectors together to facilitate semantic search, RAG (Retrieval-Augmented Generation), and memory for AI agents.

Key Features

• Hybrid Search: Combines semantic vector search with keyword-based search (BM25), incorporating metadata filtering and re-ranking.
• Embedding Management: Supports importing pre-existing vectors or automatically generating them during data ingestion via built-in modules (e.g., OpenAI, Cohere, Hugging Face, or local models like Ollama/Model2Vec).
• Indexing and Scaling: Offers sharding, replication, flat indexes for smaller datasets, and HNSW indexes for large-scale data, as well as multi-tenancy support for data isolation.

## Vector database types

1. Weaviate

Advantages
- Built-in vectorization integrations.
- Image and text similarity search.
- Hybrid search (semantic + keyword).
- Metadata filtering.
- Supports your existing CLIP workflow.
Disadvantages
- More configuration when combining different vectorization models.
- Some vectorizer integrations require separate inference services.

2. Qdrant

Advantages
- Named vectors for different embedding models.
- Excellent metadata filtering.
- Dense and sparse vector search.
- Hybrid retrieval.
- Full control over embedding generation.
Disadvantages
- You generally implement your own embedding pipeline.
- Document parsing and model orchestration are external responsibilities.

3. Milvus

Advantages
- Designed for large-scale vector workloads.
- Multiple vector types and indexing options.
- Supports multimodal search architectures.
Disadvantages
- More infrastructure complexity.
- Probably unnecessary for an initial project.

4. Pinecone

Advantages
- Managed infrastructure.
- Minimal database maintenance.
- Dense and sparse vector retrieval.
Disadvantages
- Less control over self-hosted infrastructure.
- Cloud-service costs and vendor dependency.

![alt text](<VectorDB comparation.png>)

Finished the learning path “Vector Databases Professional Certificate by Weaviate”! Check it out: https://www.linkedin.com/learning/certificates/b969160ed47e03409560582a01f268ab00475391dfad868f6c7638aba351b3c6?trk=share_certificate 

Finished the course “Vector Databases in Practice: Deep Dive” by JP Hwang! Check it out: https://www.linkedin.com/learning/certificates/2a851aebf1800fc4bbd5a8b32ae79fc62855a02a1f6d7601fd649a60c5a74daf?trk=share_certificate #databasedevelopment #vectordatabases #artificialintelligence.

