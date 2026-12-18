# EventDetails

One delivery or engagement event recorded for a recipient.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **str** | Transaction identifier of the send that produced this event. | 
**message_id** | **str** | Message identifier for the recipient that produced this event. | 
**var_from** | **str** | Sender email address, when retained in the delivery log. | 
**to** | **str** | Recipient email address, when retained in the delivery log. | 
**subject** | **str** | Email subject, when retained in the delivery log. | 
**type** | [**EventType**](EventType.md) |  | 
**var_date** | **datetime** | UTC timestamp at which the event was recorded. | 
**channel_name** | **str** | Name of the channel that sent the message, when one was recorded. | 
**message_category** | [**EventMessageCategory**](EventMessageCategory.md) |  | [optional] 
**next_try_on** | **datetime** | UTC timestamp at which a temporarily failed delivery will be retried. | [optional] 
**message** | **str** | Error or bounce detail, when the event includes one. | 
**ip_address** | **str** | Sending IP address, when the event records one. | 
**pool_name** | **str** | Name of the sending IP pool, when the event records one. | 

## Example

```python
from ElasticEmail.models.event_details import EventDetails

# TODO update the JSON string below
json = "{}"
# create an instance of EventDetails from a JSON string
event_details_instance = EventDetails.from_json(json)
# print the JSON string representation of the object
print(EventDetails.to_json())

# convert the object into a dict
event_details_dict = event_details_instance.to_dict()
# create an instance of EventDetails from a dict
event_details_from_dict = EventDetails.from_dict(event_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


