# ContactDetails

A contact.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The contact&#39;s email address. | 
**status** | [**ContactStatus**](ContactStatus.md) |  | 
**marketing_blocked_reason** | **str** | Why the contact&#39;s status stops marketing email, such as campaigns and automations; null when it does not. Only the status is considered here. When an email is sent, it can also be stopped by the account&#39;s block list, its plan, a remediation or the contact&#39;s score. | [optional] 
**transactional_blocked_reason** | **str** | Why the contact&#39;s status stops transactional email; null when it does not. Only the status is considered here, as for marketing email. | [optional] 
**first_name** | **str** | The contact&#39;s first name. | [optional] 
**last_name** | **str** | The contact&#39;s last name. | [optional] 
**custom_fields** | [**List[ContactCustomField]**](ContactCustomField.md) | The contact&#39;s values for the account&#39;s custom contact fields. | [optional] 
**consent** | [**ContactConsent**](ContactConsent.md) |  | [optional] 
**source** | [**ContactSource**](ContactSource.md) |  | 
**source_info** | **str** | More about where the contact was added from, when recorded. | [optional] 
**date_added** | **datetime** | When the contact was added. | [optional] 
**date_updated** | **datetime** | When the contact was last changed. | [optional] 
**status_change_date** | **datetime** | When the contact&#39;s status last changed. | [optional] 
**activity** | [**ContactActivity**](ContactActivity.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.contact_details import ContactDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ContactDetails from a JSON string
contact_details_instance = ContactDetails.from_json(json)
# print the JSON string representation of the object
print(ContactDetails.to_json())

# convert the object into a dict
contact_details_dict = contact_details_instance.to_dict()
# create an instance of ContactDetails from a dict
contact_details_from_dict = ContactDetails.from_dict(contact_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


