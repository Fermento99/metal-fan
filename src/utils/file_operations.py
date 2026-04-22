entry_string = '\t{ band_name: "{band_name}", start_date:"{start_date}", end_date:"{end_date}" }'

def save_bands(festival_name, bands):
    file = open('./output/{}.json'.format(festival_name), 'w')
    file.write('[\n')
    band_lines = ',\n'.join(['\t' + str(band).replace('\'', '"') for band in bands])
    file.write(band_lines)
    file.write('\n]\n')
    file.close()