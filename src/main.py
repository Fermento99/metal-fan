import sys

from site_crawlers.crawler_map import FESTIVALS, choose_crawler
from utils.file_operations import save_bands

def wrong_festival_info():
    print('please, select a viable festival:')
    print(FESTIVALS)

def main():
    if len(sys.argv) == 1:
        wrong_festival_info()
    else:
        festival_name = sys.argv[1].lower()
        bands = choose_crawler(festival_name)
        save_bands(festival_name, bands)
        
if __name__ == "__main__":
    main()