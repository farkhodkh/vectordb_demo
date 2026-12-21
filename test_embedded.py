import weaviate

client = weaviate.connect_to_embedded(
    port=8099,
    grpc_port=50099,
    persistence_data_path="/Users/farkhodkh/NLP/VectorDB/weaviate_data2",
)
print("READY:", client.is_ready())
client.close()
