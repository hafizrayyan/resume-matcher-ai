from src.matcher.data_gen import gene_all

def test_same_data():
    fi = gene_all()
    se = gene_all()
    assert fi == se 