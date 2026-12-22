import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

from elexon_api_error import ElexonAPIError, retry_codes, create_error_message

class ElexonDownloader:
    BASE_URL = 'https://data.elexon.co.uk/bmrs/api/v1/'
    retry_policy = Retry(
        total=5,
        backoff_factor=0.1,
        allowed_methods=['GET'],
        status_forcelist=retry_codes,
        raise_on_status=False
    )

    def __init__(self):
        self.session = requests.Session()
        self.session.mount(self.BASE_URL, HTTPAdapter(max_retries=self.retry_policy))

    def __repr__(self):
        return f'ElexonDownloader for {self.BASE_URL}'

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        self.session.close()

    def get_data(self, request_url, args=None):
        if args is None:
            args = {}
        full_url = self.BASE_URL + request_url
        new_args = self.check_args_and_add_defaults(args)
        response = self.request_data_from_session(new_args, full_url)
        output = self.get_data_from_response(response, new_args)
        return output
    
    def check_args_and_add_defaults(self, args):
        self.check_args_is_a_dict(args)
        new_args = args.copy()
        if 'format' not in new_args:
            new_args['format'] = 'json'
        return new_args

    def request_data_from_session(self, args, full_url):
        try:
            response = self.session.get(full_url, params=args, timeout=1)
            response.raise_for_status()
        except requests.exceptions.HTTPError as exc:
            self.error_handle(exc, self.retry_policy.total)
        return response

    def get_data_from_response(self, response, args):
        # TODO: do different things depending on args['format']
        records = response.json()['data']
        dataframe = pd.DataFrame.from_records(records)
        return dataframe

    def check_args_is_a_dict(self, args):
        if not isinstance(args, dict):
            raise TypeError(f'Args must be a dict, was given a {type(args)}.')

    def error_handle(self, exc, retries):
        status_code = exc.response.status_code
        error_message = create_error_message(status_code, retries)
        raise ElexonAPIError(error_message) from exc
