# ContactActivity

The email a contact got, and what the contact did with it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_sent** | **int** | How many emails were sent to the contact. | 
**total_failed** | **int** | How many emails to the contact failed. | 
**total_opened** | **int** | How many times the contact opened an email. | 
**total_clicked** | **int** | How many times the contact clicked a link in an email. | 
**last_sent** | **datetime** | When an email was last sent to the contact. | [optional] 
**last_opened** | **datetime** | When the contact last opened an email. | [optional] 
**last_clicked** | **datetime** | When the contact last clicked a link in an email. | [optional] 
**last_failed** | **datetime** | When an email to the contact last failed. | [optional] 
**last_ip** | **str** | The IP address of the contact&#39;s last open or click. | [optional] 
**error_code** | **int** | The error code of the last failed email, when recorded. | [optional] 
**friendly_error_message** | **str** | A readable description of the last failure, when recorded. | [optional] 

## Example

```python
from ElasticEmail.models.contact_activity import ContactActivity

# TODO update the JSON string below
json = "{}"
# create an instance of ContactActivity from a JSON string
contact_activity_instance = ContactActivity.from_json(json)
# print the JSON string representation of the object
print(ContactActivity.to_json())

# convert the object into a dict
contact_activity_dict = contact_activity_instance.to_dict()
# create an instance of ContactActivity from a dict
contact_activity_from_dict = ContactActivity.from_dict(contact_activity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


