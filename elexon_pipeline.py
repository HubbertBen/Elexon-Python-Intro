import argparse
import datetime as dt
import json

import pandas as pd

from elexon_downloader import ElexonDownloader
from elexon_saver import ElexonSaver

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--request-url', type=str, required=True)
    parser.add_argument('--from-date', type=dt.date.fromisoformat)
    parser.add_argument('--to-date', type=dt.date.fromisoformat)
    parser.add_argument('--request-args', type=json.loads, default={})
    parser.add_argument('--save', nargs='?', const='Output', default=None)
    args = parser.parse_args()
    return args

def verify_and_return_args(args):
    request_url = args.request_url
    from_date = args.from_date
    to_date = args.to_date
    request_args = args.request_args
    verify_from_and_to(from_date, to_date, request_args)
    
    if 'from' not in request_args:
        request_args['from'] = from_date
    if 'to' not in request_args:
        request_args['to'] = to_date
    save = args.save

    return request_url, request_args, save

def verify_from_and_to(from_date, to_date, request_args):
    # TODO: do something if from is in from_date and also in request_args, and same for to_date.
    if bool(from_date) != bool(to_date):
        raise ValueError("You need to set either both --from-date and --to-date, or neither.")

def main():
    args = parse_args()
    request_url, request_args, save = verify_and_return_args(args)

    with ElexonDownloader() as downloader:
        raw_data = downloader.get_data(request_url, args=request_args)
    df = pd.DataFrame.from_records(raw_data)

    if save is not None:
        elexon_saver = ElexonSaver(save, request_url)
        elexon_saver.save(df)

if __name__ == '__main__':
    main()
