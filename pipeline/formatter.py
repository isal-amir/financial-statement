import json
import re

def safe_json_loads(text):
    
    try:
        # filter ambil json
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            return None
        
        json_str = match.group()

        return json.loads(json_str)
    except Exception as e:
        print("FAILED PARSE:", text)
        return None


def aggregate_results(results):

    final = {
        "nama_perusahaan": None,
        "tahun": None,
        "asset": None,
        "pendapatan": None,
        "laba_bersih": None
    }

    for r in results:
        for key in final:

            # isi kalau masih kosong
            if final[key] is None and r.get(key) is not None:
                final[key] = r[key]
    print("final result: ")
    print(final)
    return final