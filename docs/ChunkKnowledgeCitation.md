# ChunkKnowledgeCitation

ChunkKnowledgeCitation 的公开协议结构。 / Public contract for chunk knowledge citation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**chunk_id** | **int** | 字段 chunkId / chunk id field。 |
**score** | **float** | 字段 score / score field。 |
**source** | **str** | 字段 source / source field。 |
**reference_id** | **int** | 字段 referenceId / reference id field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.chunk_knowledge_citation import ChunkKnowledgeCitation

# TODO update the JSON string below
json = "{}"
# create an instance of ChunkKnowledgeCitation from a JSON string
chunk_knowledge_citation_instance = ChunkKnowledgeCitation.from_json(json)
# print the JSON string representation of the object
print(ChunkKnowledgeCitation.to_json())

# convert the object into a dict
chunk_knowledge_citation_dict = chunk_knowledge_citation_instance.to_dict()
# create an instance of ChunkKnowledgeCitation from a dict
chunk_knowledge_citation_from_dict = ChunkKnowledgeCitation.from_dict(chunk_knowledge_citation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


