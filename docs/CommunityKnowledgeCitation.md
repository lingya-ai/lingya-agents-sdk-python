# CommunityKnowledgeCitation

CommunityKnowledgeCitation 的公开协议结构。 / Public contract for community knowledge citation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**community_id** | **int** | 字段 communityId / community id field。 |
**title** | **str** | 标题 / title。 |
**summary** | **str** | 字段 summary / summary field。 | [optional]
**reference_id** | **int** | 字段 referenceId / reference id field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.community_knowledge_citation import CommunityKnowledgeCitation

# TODO update the JSON string below
json = "{}"
# create an instance of CommunityKnowledgeCitation from a JSON string
community_knowledge_citation_instance = CommunityKnowledgeCitation.from_json(json)
# print the JSON string representation of the object
print(CommunityKnowledgeCitation.to_json())

# convert the object into a dict
community_knowledge_citation_dict = community_knowledge_citation_instance.to_dict()
# create an instance of CommunityKnowledgeCitation from a dict
community_knowledge_citation_from_dict = CommunityKnowledgeCitation.from_dict(community_knowledge_citation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


