# SegmentToAdd

A new segment.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name for the segment, at most 128 characters, without a slash, backslash, newline or tab. It must not be the name of another list or segment on the account, nor &#39;All Contacts&#39;, the built-in segment of every contact. | 
**rule** | **str** | Rule that selects the segment&#39;s contacts, with at least one complete condition, such as Status &#x3D; Active. Help with rules: https://help.elasticemail.com/en/articles/5162182-segment-rules | 

## Example

```python
from ElasticEmail.models.segment_to_add import SegmentToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of SegmentToAdd from a JSON string
segment_to_add_instance = SegmentToAdd.from_json(json)
# print the JSON string representation of the object
print(SegmentToAdd.to_json())

# convert the object into a dict
segment_to_add_dict = segment_to_add_instance.to_dict()
# create an instance of SegmentToAdd from a dict
segment_to_add_from_dict = SegmentToAdd.from_dict(segment_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


