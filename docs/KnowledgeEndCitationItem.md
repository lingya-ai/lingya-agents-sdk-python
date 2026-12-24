# KnowledgeEndCitationItem

KnowledgeEndCitationItem 的公开协议结构。 / Public contract for knowledge end citation item.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 引用类型（CHUNK / ENTITY / CLAIM）。 / Citation type (CHUNK / ENTITY / CLAIM). |
**reference_id** | **int** | 对应实体的真实主键 ID。 / Primary key ID of the referenced knowledge entity. |
**document_id** | **int** | 关联文档 ID（仅 CHUNK 类型非空）。 / Associated document ID (non-null for CHUNK citations). | [optional]
**knowledge_base_id** | **int** | 关联知识库 ID。 / Associated knowledge base ID. | [optional]
**version_id** | **int** | 关联知识版本 ID。 / Associated knowledge version ID. | [optional]

## Example

```python
from lingya_agents_sdk.models.knowledge_end_citation_item import KnowledgeEndCitationItem

# TODO update the JSON string below
json = "{}"
# create an instance of KnowledgeEndCitationItem from a JSON string
knowledge_end_citation_item_instance = KnowledgeEndCitationItem.from_json(json)
# print the JSON string representation of the object
print(KnowledgeEndCitationItem.to_json())

# convert the object into a dict
knowledge_end_citation_item_dict = knowledge_end_citation_item_instance.to_dict()
# create an instance of KnowledgeEndCitationItem from a dict
knowledge_end_citation_item_from_dict = KnowledgeEndCitationItem.from_dict(knowledge_end_citation_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


