import re
from functools import lru_cache
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# kamus kecil untuk kata tidak baku
KAMUS = {'gk':'tidak','ga':'tidak','gak':'tidak','g':'tidak','tdk':'tidak','nggak':'tidak','enggak':'tidak',
         'bgt':'banget','bngt':'banget','bgs':'bagus','brg':'barang','yg':'yang','dgn':'dengan',
         'sdh':'sudah','udh':'sudah','udah':'sudah','blm':'belum','krn':'karena','tp':'tapi','jg':'juga'}
NEGASI = {'tidak','bukan','belum','kurang','jangan','tapi'}   # jangan dihapus
STOPWORD = set(StopWordRemoverFactory().get_stop_words()) - NEGASI
_stemmer = StemmerFactory().create_stemmer()

@lru_cache(maxsize=None)
def stem(kata):
    return _stemmer.stem(kata)

def tahapan(teks):
    """Kembalikan hasil setiap tahap preprocessing secara berurutan."""
    kecil = str(teks).lower().replace('\\n', ' ')                   # case folding
    huruf = re.sub(r'http\S+|[^a-z\s]', ' ', kecil)                  # angka, tanda baca, emoji
    rapi = re.sub(r'(.)\1{2,}', r'\1', huruf)                        # bagusss -> bagus
    normal = [KAMUS.get(k, k) for k in rapi.split()]                 # tokenizing + normalisasi
    penting = [k for k in normal if k not in STOPWORD]               # stopword removal
    dasar = [stem(k) for k in penting]                               # stemming
    return {
        'Huruf kecil': kecil,
        'Buang simbol dan huruf berulang': ' '.join(rapi.split()),
        'Normalisasi kata': ' '.join(normal),
        'Buang stopword': ' '.join(penting),
        'Stemming': ' '.join(dasar),
    }

def bersihkan(teks):
    return tahapan(teks)['Stemming']
