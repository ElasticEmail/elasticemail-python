# TemplateCategoryItem

A template summary returned by category, without its body.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The template name. | 
**template_type** | [**TemplateType**](TemplateType.md) |  | 
**date_added** | **datetime** | When the template was created. | 
**subject** | **str** | The subject, if any. | [optional] 
**template_scope** | [**ListedTemplateScope**](ListedTemplateScope.md) |  | 
**is_public** | **bool** | Whether this record belongs to the selected gallery rather than the account. | 

## Example

```python
from ElasticEmail.models.template_category_item import TemplateCategoryItem

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateCategoryItem from a JSON string
template_category_item_instance = TemplateCategoryItem.from_json(json)
# print the JSON string representation of the object
print(TemplateCategoryItem.to_json())

# convert the object into a dict
template_category_item_dict = template_category_item_instance.to_dict()
# create an instance of TemplateCategoryItem from a dict
template_category_item_from_dict = TemplateCategoryItem.from_dict(template_category_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


