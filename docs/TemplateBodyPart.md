# TemplateBodyPart

One part of a template body.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_type** | [**TemplateBodyType**](TemplateBodyType.md) |  | 
**content** | **str** | The part&#39;s content. | [optional] 
**charset** | **str** | Character set of the content, e.g. utf-8, when applicable. | [optional] 

## Example

```python
from ElasticEmail.models.template_body_part import TemplateBodyPart

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateBodyPart from a JSON string
template_body_part_instance = TemplateBodyPart.from_json(json)
# print the JSON string representation of the object
print(TemplateBodyPart.to_json())

# convert the object into a dict
template_body_part_dict = template_body_part_instance.to_dict()
# create an instance of TemplateBodyPart from a dict
template_body_part_from_dict = TemplateBodyPart.from_dict(template_body_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


