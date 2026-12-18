# TemplateToSave

Complete definition used to create or replace a template. A PUT is destructive: a field left out clears the stored value, so first read the template and send every value that must remain.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Unique name for the template. It is required for create and update; an update may rename the template by supplying a different name. Renames preserve letter case exactly. | 
**subject** | **str** | The email subject, or null to clear it on an update. | [optional] 
**body** | [**List[TemplateBodyPart]**](TemplateBodyPart.md) | The HTML, CSS, plain-text and AMP body parts, or null to clear the body on an update. Each ContentType may appear at most once. | [optional] 
**template_scope** | [**TemplateScope**](TemplateScope.md) |  | 

## Example

```python
from ElasticEmail.models.template_to_save import TemplateToSave

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateToSave from a JSON string
template_to_save_instance = TemplateToSave.from_json(json)
# print the JSON string representation of the object
print(TemplateToSave.to_json())

# convert the object into a dict
template_to_save_dict = template_to_save_instance.to_dict()
# create an instance of TemplateToSave from a dict
template_to_save_from_dict = TemplateToSave.from_dict(template_to_save_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


