import numpy as np

def pearson(metric, nrp):
    metric_values = []
    nrp_values = []

    for node in nrp:
        metric_values.append(metric[node])
        nrp_values.append(nrp[node])

    matrix = np.corrcoef(metric_values, nrp_values) #np.corrcoef değişkenler arasındaki Pearson korelasyon katsayısı matrisini hesaplar
    return float(matrix[0,1])


def correlate_all(metrics, nrp):
    results = {}

    for name in metrics:
        results[name] = pearson(metrics[name], nrp)

    return results


def best_metric(results):
    return max(results, key=results.get) #key=results.get ile anahtarları değerlerine göre karşılaştırıyoruz.