# ElasticEmail.FilesApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**files_by_name_delete**](FilesApi.md#files_by_name_delete) | **DELETE** /files/{name} | Delete File
[**files_by_name_get**](FilesApi.md#files_by_name_get) | **GET** /files/{name} | Download File
[**files_by_name_info_get**](FilesApi.md#files_by_name_info_get) | **GET** /files/{name}/info | Load File Details
[**files_get**](FilesApi.md#files_get) | **GET** /files | List Files
[**files_post**](FilesApi.md#files_post) | **POST** /files | Upload File


# **files_by_name_delete**
> Api5Envelope files_by_name_delete(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete File

Permanently deletes all of the account's files with the given name, including any historical duplicates. Required Access Level: ModifyFiles

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api5_envelope import Api5Envelope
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
    api_instance = ElasticEmail.FilesApi(api_client)
    name = 'name_example' # str | Name of the files to delete. Every file with this name on the account is removed.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete File
        api_response = api_instance.files_by_name_delete(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of FilesApi->files_by_name_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FilesApi->files_by_name_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the files to delete. Every file with this name on the account is removed. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**Api5Envelope**](Api5Envelope.md)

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

# **files_by_name_get**
> bytes files_by_name_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Download File

Downloads the file bytes. Errors are returned as problem responses instead of file content. Required Access Level: ViewFiles

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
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
    api_instance = ElasticEmail.FilesApi(api_client)
    name = 'name_example' # str | Name of the file to download.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Download File
        api_response = api_instance.files_by_name_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of FilesApi->files_by_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FilesApi->files_by_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the file to download. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

**bytes**

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/*, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **files_by_name_info_get**
> StoredFileApi5Envelope files_by_name_info_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Load File Details

Returns metadata for a file owned by the account. Required Access Level: ViewFiles

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.stored_file_api5_envelope import StoredFileApi5Envelope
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
    api_instance = ElasticEmail.FilesApi(api_client)
    name = 'name_example' # str | Name of the file.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Load File Details
        api_response = api_instance.files_by_name_info_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of FilesApi->files_by_name_info_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FilesApi->files_by_name_info_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the file. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**StoredFileApi5Envelope**](StoredFileApi5Envelope.md)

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

# **files_get**
> StoredFileListApi5Envelope files_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Files

Returns a page of files owned by the account, ordered by creation ID ascending. Required Access Level: ViewFiles

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.stored_file_list_api5_envelope import StoredFileListApi5Envelope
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
    api_instance = ElasticEmail.FilesApi(api_client)
    limit = 50 # int | Maximum number of files to return. (optional) (default to 50)
    offset = 0 # int | Number of files to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Files
        api_response = api_instance.files_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of FilesApi->files_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FilesApi->files_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Maximum number of files to return. | [optional] [default to 50]
 **offset** | **int**| Number of files to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**StoredFileListApi5Envelope**](StoredFileListApi5Envelope.md)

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

# **files_post**
> StoredFileApi5Envelope files_post(body, content_disposition=content_disposition, expires_after_days=expires_after_days, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Upload File

Uploads one file sent as the raw request body, with its name in Content-Disposition. Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. Required Access Level: ModifyFiles

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.stored_file_api5_envelope import StoredFileApi5Envelope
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
    api_instance = ElasticEmail.FilesApi(api_client)
    body = None # bytes | Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File sent as the whole body, with its name in Content-Disposition.
    content_disposition = 'content_disposition_example' # str | The file's name, as attachment; filename=\"name.ext\" (or filename*= for a non-ASCII name). (optional)
    expires_after_days = 35 # int | Days to retain the file; defaults to 35. A value of zero or less means no expiry. (optional) (default to 35)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Upload File
        api_response = api_instance.files_post(body, content_disposition=content_disposition, expires_after_days=expires_after_days, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of FilesApi->files_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FilesApi->files_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | **bytes**| Send the file&#39;s raw bytes as the whole body, not JSON or multipart, with the file&#39;s own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation&#39;s other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File sent as the whole body, with its name in Content-Disposition. | 
 **content_disposition** | **str**| The file&#39;s name, as attachment; filename&#x3D;\&quot;name.ext\&quot; (or filename*&#x3D; for a non-ASCII name). | [optional] 
 **expires_after_days** | **int**| Days to retain the file; defaults to 35. A value of zero or less means no expiry. | [optional] [default to 35]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**StoredFileApi5Envelope**](StoredFileApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/octet-stream
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

