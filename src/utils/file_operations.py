from io import TextIOWrapper
import os


def save_json(file: TextIOWrapper, bands: dict):
    file.write('[\n')
    band_lines = ',\n'.join(['\t' + str(band).replace('\'', '"') for band in bands])
    file.write(band_lines)
    file.write('\n]\n')


def save_csv(file: TextIOWrapper, bands: dict):
    keys = [key for key in bands[0]]
    file.write(','.join(keys))
    file.write('\n')
    for band in bands:
        for key in keys:
            file.write('{},'.format(band[key]))
        file.write('\n')
    file.write('\n')

    

def save_bands(festival_name, bands, format):
    if not os.path.isdir('./output'):
        os.mkdir('./output')
    
    file = open('./output/{}.{}'.format(festival_name, format), 'w', encoding='utf-8')
    if format == 'json':
        save_json(file, bands)
    if format == 'csv':
        save_csv(file, bands)
    file.close()