# SegmentChanges

Changes to a segment. A field left out, or sent as null, keeps its current value.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New name, as for a new segment. Left out or null keeps the current one; a blank name is refused. | [optional] 
**rule** | **str** | New rule, as for a new segment. Left out or null keeps the current one; a blank rule is refused. | [optional] 

## Example

```python
from ElasticEmail.models.segment_changes import SegmentChanges

# TODO update the JSON string below
json = "{}"
# create an instance of SegmentChanges from a JSON string
segment_changes_instance = SegmentChanges.from_json(json)
# print the JSON string representation of the object
print(SegmentChanges.to_json())

# convert the object into a dict
segment_changes_dict = segment_changes_instance.to_dict()
# create an instance of SegmentChanges from a dict
segment_changes_from_dict = SegmentChanges.from_dict(segment_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


