# PlanApprovalResult

PlanApprovalResult 的公开协议结构。 / Public contract for plan approval result.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**success** | **bool** | 字段 success / success field。 |

## Example

```python
from lingya_agents_sdk.models.plan_approval_result import PlanApprovalResult

# TODO update the JSON string below
json = "{}"
# create an instance of PlanApprovalResult from a JSON string
plan_approval_result_instance = PlanApprovalResult.from_json(json)
# print the JSON string representation of the object
print(PlanApprovalResult.to_json())

# convert the object into a dict
plan_approval_result_dict = plan_approval_result_instance.to_dict()
# create an instance of PlanApprovalResult from a dict
plan_approval_result_from_dict = PlanApprovalResult.from_dict(plan_approval_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


