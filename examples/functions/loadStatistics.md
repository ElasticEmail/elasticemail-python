# Load Statistics

This guide will walk you through steps of loading basic delivery statistics from your account using the Python library. 

*Required Access Level: ViewReports*

## What statistics are returned?
When using Elastic Email you send emails to your contacts from that we create some statistics reports for you eg. number of emails sent, number of delivered messages, number of bounced messages, number of unsubscribed messages etc.

## Preparation
Install Python 3.

Install ElasticEmail library.

Eg. run in terminal `pip install ElasticEmail` to install from PyPi repository.

Create a new Python file `snippet.py` and open it in editor of your preference eg. PyCharm (https://www.jetbrains.com/pycharm/download/)

## Let's dig into the code

Put the below code to your file.

Load libraries using below code:

```python
import os
import sys
from datetime import datetime
import ElasticEmail
```

Read your API key from the `ELASTICEMAIL_API_KEY` environment variable and stop with a clear message if it isn't set (remember to check a required access level).

Defining the host is optional and defaults to https://api.elasticemail.com/v5

```python
configuration = ElasticEmail.Configuration()
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key
```

Pass configuration to an api client and make it instance available under `api_client` name:
```
with ElasticEmail.ApiClient(configuration) as api_client:
```

Create an instance of StatisticsApi that will be used to get basic send statistics.

```python
    api_instance = ElasticEmail.StatisticsApi(api_client)
```

First you need to specify a date range:
- from date
- to date – optional

> Find out more by checking our API's documentation: https://elasticemail.com/developers/api-documentation/rest-api#operation/statisticsGet


```python
    _from = datetime(2026,11,1,00,00,00)
    to = datetime(2026,11,30,00,00,00)
```

Use try & except block to call `statistics_get` method from the API to load the statistics for that date range and print the main counters (`to` is optional, leave it out to count up to now): 

```python
    try:
        # Load Statistics
        api_response = api_instance.statistics_get(var_from=_from, to=to)
        print("Statistics from 2026-11-01 to 2026-11-30")
        print(f"Recipients: {api_response.data.recipients}")
        print(f"Delivered: {api_response.data.delivered}")
        print(f"Opened: {api_response.data.opened}")
        print(f"Clicked: {api_response.data.clicked}")
        print(f"Bounced: {api_response.data.bounced}")
        print(f"Unsubscribed: {api_response.data.unsubscribed}")
    except ElasticEmail.ApiException as e:
        print("Exception when calling StatisticsApi->statistics_get: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```


## The whole code to copy and paste:

```python
import os
import sys
from datetime import datetime
import ElasticEmail

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Load statistics
Example api call that loads basic statistics.
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.StatisticsApi(api_client)
    
    _from = datetime(2026,11,1,00,00,00)  # datetime | Starting date for search in YYYY-MM-DDThh:mm:ss format.
    to = datetime(2026,11,30,00,00,00)  # datetime | Ending date for search in YYYY-MM-DDThh:mm:ss format. (optional)

    try:
        # Load Statistics
        api_response = api_instance.statistics_get(var_from=_from, to=to)
        print("Statistics from 2026-11-01 to 2026-11-30")
        print(f"Recipients: {api_response.data.recipients}")
        print(f"Delivered: {api_response.data.delivered}")
        print(f"Opened: {api_response.data.opened}")
        print(f"Clicked: {api_response.data.clicked}")
        print(f"Bounced: {api_response.data.bounced}")
        print(f"Unsubscribed: {api_response.data.unsubscribed}")
    except ElasticEmail.ApiException as e:
        print("Exception when calling StatisticsApi->statistics_get: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```

## Run the code
Set your API key in the environment, then run the file:
```
export ELASTICEMAIL_API_KEY=...
python3 snippet.py
```
