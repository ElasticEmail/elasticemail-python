# ElasticEmail.EventsApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**events_by_transactionid_get**](EventsApi.md#events_by_transactionid_get) | **GET** /events/{transactionId} | List Transaction Events
[**events_channels_by_name_export_post**](EventsApi.md#events_channels_by_name_export_post) | **POST** /events/channels/{name}/export | Export Channel Events
[**events_channels_by_name_get**](EventsApi.md#events_channels_by_name_get) | **GET** /events/channels/{name} | List Channel Events
[**events_channels_export_by_id_status_get**](EventsApi.md#events_channels_export_by_id_status_get) | **GET** /events/channels/export/{id}/status | Get Channel Event Export Status
[**events_export_by_id_status_get**](EventsApi.md#events_export_by_id_status_get) | **GET** /events/export/{id}/status | Get Event Export Status
[**events_export_post**](EventsApi.md#events_export_post) | **POST** /events/export | Export Events
[**events_get**](EventsApi.md#events_get) | **GET** /events | List Events
[**events_messages_by_msgid_get**](EventsApi.md#events_messages_by_msgid_get) | **GET** /events/messages/{msgid} | Load Message Event History


# **events_by_transactionid_get**
> EventDetailsListApi5Envelope events_by_transactionid_get(transaction_id, var_from=var_from, to=to, order_by=order_by, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Transaction Events

Returns a page of delivery and engagement events for one transaction. Follow the page.next operation when page.has_more is true. Required Access Level: ViewReports

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_details_list_api5_envelope import EventDetailsListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    transaction_id = 'transaction_id_example' # str | Transaction identifier returned when the email was sent.
    var_from = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. (optional)
    order_by = ElasticEmail.EventOrderBy() # EventOrderBy | Ordering for event timestamps. (optional)
    limit = 50 # int | How many events to return. (optional) (default to 50)
    offset = 0 # int | How many matching events to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Transaction Events
        api_response = api_instance.events_by_transactionid_get(transaction_id, var_from=var_from, to=to, order_by=order_by, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_by_transactionid_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_by_transactionid_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transaction_id** | **str**| Transaction identifier returned when the email was sent. | 
 **var_from** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. | [optional] 
 **to** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. | [optional] 
 **order_by** | [**EventOrderBy**](.md)| Ordering for event timestamps. | [optional] 
 **limit** | **int**| How many events to return. | [optional] [default to 50]
 **offset** | **int**| How many matching events to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventDetailsListApi5Envelope**](EventDetailsListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_channels_by_name_export_post**
> EventExportApi5Envelope events_channels_by_name_export_post(name, event_types=event_types, var_from=var_from, to=to, file_format=file_format, compression_format=compression_format, file_name=file_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Export Channel Events

Starts an asynchronous export of delivery and engagement events for one channel. Poll the returned status operation until the export is Ready. Required Access Level: Export

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_export_api5_envelope import EventExportApi5Envelope
from ElasticEmail.models.event_type import EventType
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    name = 'name_example' # str | Name of the channel whose events are exported.
    event_types = [ElasticEmail.EventType()] # List[EventType] | Event types to include. Omit to include every public event type. (optional)
    var_from = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. (optional)
    file_format = ElasticEmail.EventExportFileFormat() # EventExportFileFormat | Format of the generated export file. (optional)
    compression_format = ElasticEmail.EventExportCompressionFormat() # EventExportCompressionFormat | Compression applied to the generated export file. (optional)
    file_name = 'file_name_example' # str | Optional name for the generated export file. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Export Channel Events
        api_response = api_instance.events_channels_by_name_export_post(name, event_types=event_types, var_from=var_from, to=to, file_format=file_format, compression_format=compression_format, file_name=file_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_channels_by_name_export_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_channels_by_name_export_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the channel whose events are exported. | 
 **event_types** | [**List[EventType]**](EventType.md)| Event types to include. Omit to include every public event type. | [optional] 
 **var_from** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. | [optional] 
 **to** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. | [optional] 
 **file_format** | [**EventExportFileFormat**](.md)| Format of the generated export file. | [optional] 
 **compression_format** | [**EventExportCompressionFormat**](.md)| Compression applied to the generated export file. | [optional] 
 **file_name** | **str**| Optional name for the generated export file. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventExportApi5Envelope**](EventExportApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_channels_by_name_get**
> EventDetailsListApi5Envelope events_channels_by_name_get(name, event_types=event_types, var_from=var_from, to=to, order_by=order_by, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Channel Events

Returns a page of delivery and engagement events for one channel. Follow the page.next operation when page.has_more is true. Required Access Level: ViewReports

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_details_list_api5_envelope import EventDetailsListApi5Envelope
from ElasticEmail.models.event_type import EventType
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    name = 'name_example' # str | Name of the channel whose events are returned.
    event_types = [ElasticEmail.EventType()] # List[EventType] | Event types to include. Omit to include every public event type. (optional)
    var_from = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. (optional)
    order_by = ElasticEmail.EventOrderBy() # EventOrderBy | Ordering for event timestamps. (optional)
    limit = 50 # int | How many events to return. (optional) (default to 50)
    offset = 0 # int | How many matching events to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Channel Events
        api_response = api_instance.events_channels_by_name_get(name, event_types=event_types, var_from=var_from, to=to, order_by=order_by, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_channels_by_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_channels_by_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the channel whose events are returned. | 
 **event_types** | [**List[EventType]**](EventType.md)| Event types to include. Omit to include every public event type. | [optional] 
 **var_from** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. | [optional] 
 **to** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. | [optional] 
 **order_by** | [**EventOrderBy**](.md)| Ordering for event timestamps. | [optional] 
 **limit** | **int**| How many events to return. | [optional] [default to 50]
 **offset** | **int**| How many matching events to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventDetailsListApi5Envelope**](EventDetailsListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_channels_export_by_id_status_get**
> EventExportStatusApi5Envelope events_channels_export_by_id_status_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Channel Event Export Status

Returns the current status of a channel event export. Required Access Level: Export

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_export_status_api5_envelope import EventExportStatusApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Export identifier returned when the export was started.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Channel Event Export Status
        api_response = api_instance.events_channels_export_by_id_status_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_channels_export_by_id_status_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_channels_export_by_id_status_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| Export identifier returned when the export was started. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventExportStatusApi5Envelope**](EventExportStatusApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_export_by_id_status_get**
> EventExportStatusApi5Envelope events_export_by_id_status_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Event Export Status

Returns the current status of an account event export. Required Access Level: Export

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_export_status_api5_envelope import EventExportStatusApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Export identifier returned when the export was started.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Event Export Status
        api_response = api_instance.events_export_by_id_status_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_export_by_id_status_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_export_by_id_status_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| Export identifier returned when the export was started. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventExportStatusApi5Envelope**](EventExportStatusApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_export_post**
> EventExportApi5Envelope events_export_post(event_types=event_types, var_from=var_from, to=to, file_format=file_format, compression_format=compression_format, file_name=file_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Export Events

Starts an asynchronous export of account delivery and engagement events. Poll the returned status operation until the export is Ready. Required Access Level: Export

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_export_api5_envelope import EventExportApi5Envelope
from ElasticEmail.models.event_type import EventType
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    event_types = [ElasticEmail.EventType()] # List[EventType] | Event types to include. Omit to include every public event type. (optional)
    var_from = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. (optional)
    file_format = ElasticEmail.EventExportFileFormat() # EventExportFileFormat | Format of the generated export file. (optional)
    compression_format = ElasticEmail.EventExportCompressionFormat() # EventExportCompressionFormat | Compression applied to the generated export file. (optional)
    file_name = 'file_name_example' # str | Optional name for the generated export file. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Export Events
        api_response = api_instance.events_export_post(event_types=event_types, var_from=var_from, to=to, file_format=file_format, compression_format=compression_format, file_name=file_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_export_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_export_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **event_types** | [**List[EventType]**](EventType.md)| Event types to include. Omit to include every public event type. | [optional] 
 **var_from** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. | [optional] 
 **to** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. | [optional] 
 **file_format** | [**EventExportFileFormat**](.md)| Format of the generated export file. | [optional] 
 **compression_format** | [**EventExportCompressionFormat**](.md)| Compression applied to the generated export file. | [optional] 
 **file_name** | **str**| Optional name for the generated export file. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventExportApi5Envelope**](EventExportApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_get**
> EventDetailsListApi5Envelope events_get(event_types=event_types, var_from=var_from, to=to, order_by=order_by, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Events

Returns a page of delivery and engagement events for the account. Follow the page.next operation when page.has_more is true. Required Access Level: ViewReports

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.event_details_list_api5_envelope import EventDetailsListApi5Envelope
from ElasticEmail.models.event_type import EventType
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    event_types = [ElasticEmail.EventType()] # List[EventType] | Event types to include. Omit to include every public event type. (optional)
    var_from = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime | Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. (optional)
    order_by = ElasticEmail.EventOrderBy() # EventOrderBy | Ordering for event timestamps. (optional)
    limit = 50 # int | How many events to return. (optional) (default to 50)
    offset = 0 # int | How many matching events to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Events
        api_response = api_instance.events_get(event_types=event_types, var_from=var_from, to=to, order_by=order_by, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **event_types** | [**List[EventType]**](EventType.md)| Event types to include. Omit to include every public event type. | [optional] 
 **var_from** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to start the range. | [optional] 
 **to** | **datetime**| Inclusive RFC 3339 UTC timestamp ending in Z at which to end the range. | [optional] 
 **order_by** | [**EventOrderBy**](.md)| Ordering for event timestamps. | [optional] 
 **limit** | **int**| How many events to return. | [optional] [default to 50]
 **offset** | **int**| How many matching events to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EventDetailsListApi5Envelope**](EventDetailsListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **events_messages_by_msgid_get**
> MessageEventHistoryApi5Envelope events_messages_by_msgid_get(msgid, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Load Message Event History

Returns the complete retained event history for one message ID. When the retained partition exists but no event has arrived yet, the response is Pending and its poll tells the caller how to wait. A false EventHorizon.HistoryComplete means delivery is still pending or the message's log partition has expired; inspect EventHorizon.Detail to distinguish them. Required Access Level: ViewReports

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.message_event_history_api5_envelope import MessageEventHistoryApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EventsApi(api_client)
    msgid = 'msgid_example' # str | Message identifier returned when the email was sent.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Load Message Event History
        api_response = api_instance.events_messages_by_msgid_get(msgid, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EventsApi->events_messages_by_msgid_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->events_messages_by_msgid_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **msgid** | **str**| Message identifier returned when the email was sent. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**MessageEventHistoryApi5Envelope**](MessageEventHistoryApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

