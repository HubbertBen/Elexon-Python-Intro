import argparse
import json
from elexon_downloader import ElexonDownloader
from elexon_saver import ElexonSaver

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--request-url', type=str)
    parser.add_argument('--request-args', type=json.loads)
    parser.add_argument('--output-dir', type=str)
    parser.add_argument('--save', action='store_true')
    args = parser.parse_args()
    return args

def verify_and_return_args(args):
    request_url = args.request_url
    output_dir = args.output_dir
    request_args = args.request_args
    request_args = request_args if request_args is not None else {}
    save = args.save

    verify_args(request_args, request_url)

    return request_url, output_dir, request_args, request_args, save

def verify_args(request_args, request_url):
    _from = request_args.get('from', None)
    _to = request_args.get('to', None)
    if (_from and not _to) or (not _from and _to):
        raise ValueError("You need to set either both from and to in --request-args, or neither.")
    if not request_url:
        raise ValueError("You must specify --request-url.")

if __name__ == '__main__':

    args = parse_args()
    request_url, output_dir, request_args, request_args, save = verify_and_return_args(args)

    with ElexonDownloader() as downloader:
        df = downloader.get_data(request_url, args=request_args)

    if output_dir or save:
        elexon_saver = ElexonSaver(output_dir, request_url)
        elexon_saver.save(df)
