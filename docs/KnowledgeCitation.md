# KnowledgeCitation

KnowledgeCitation 的公开协议结构。 / Public contract for knowledge citation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**chunk_id** | **int** | 字段 chunkId / chunk id field。 |
**from_subchunk** | **bool** | 字段 fromSubchunk / from subchunk field。 |
**main_chunk_score** | **float** | 字段 mainChunkScore / main chunk score field。 | [optional]
**matched_subchunks** | [**List[SubchunkMatch]**](SubchunkMatch.md) | 字段 matchedSubchunks / matched subchunks field。 |
**score** | **float** | 字段 score / score field。 |
**source** | **str** | 字段 source / source field。 |
**reference_id** | **int** | 字段 referenceId / reference id field。 | [optional]
**entity_id** | **int** | 字段 entityId / entity id field。 |
**name** | **str** | 字段 name / name field。 |
**entity_type** | **str** | 字段 entityType / entity type field。 |
**description** | **str** | 可读说明 / human-readable description。 | [optional]
**community_id** | **int** | 字段 communityId / community id field。 |
**title** | **str** | 标题 / title。 |
**summary** | **str** | 字段 summary / summary field。 | [optional]
**claim_id** | **int** | 字段 claimId / claim id field。 |
**subject** | **str** | 字段 subject / subject field。 |
**predicate** | **str** | 字段 predicate / predicate field。 |
**value** | **str** | 字段 value / value field。 | [optional]
**raw_json** | **str** | 未识别对象的原始 JSON / raw JSON for an unrecognized object。 |

## Example

```python
from lingya_agents_sdk.models.knowledge_citation import KnowledgeCitation

# TODO update the JSON string below
json = "{}"
# create an instance of KnowledgeCitation from a JSON string
knowledge_citation_instance = KnowledgeCitation.from_json(json)
# print the JSON string representation of the object
print(KnowledgeCitation.to_json())

# convert the object into a dict
knowledge_citation_dict = knowledge_citation_instance.to_dict()
# create an instance of KnowledgeCitation from a dict
knowledge_citation_from_dict = KnowledgeCitation.from_dict(knowledge_citation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


