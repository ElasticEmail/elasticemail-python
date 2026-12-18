# TemplateDetails

A stored email template.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_type** | [**TemplateType**](TemplateType.md) |  | 
**name** | **str** | The unique template name on this account. | 
**date_added** | **datetime** | When the template was created. | 
**subject** | **str** | The email subject, when one is set. | [optional] 
**body** | [**List[TemplateBodyPart]**](TemplateBodyPart.md) | The HTML, CSS, plain-text and AMP body parts, when set. | [optional] 
**template_scope** | [**TemplateScope**](TemplateScope.md) |  | 

## Example

```python
from ElasticEmail.models.template_details import TemplateDetails

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateDetails from a JSON string
template_details_instance = TemplateDetails.from_json(json)
# print the JSON string representation of the object
print(TemplateDetails.to_json())

# convert the object into a dict
template_details_dict = template_details_instance.to_dict()
# create an instance of TemplateDetails from a dict
template_details_from_dict = TemplateDetails.from_dict(template_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


