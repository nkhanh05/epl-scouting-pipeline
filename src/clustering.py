import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import os

def load_and_preprocess_data(filepath='data/processed/result.csv'):
    """Đọc và tiền xử lý dữ liệu"""
    try:
        df = pd.read_csv(filepath, na_values=['N/a', 'NA', 'NaN'])
        return df.iloc[:, 5:].fillna(0)
    except Exception as e:
        print(f"Lỗi khi đọc file: {e}")
        return None

def scale_data(data):
    """Chuẩn hóa dữ liệu"""
    scaler = StandardScaler()
    return scaler.fit_transform(data), scaler

def perform_clustering(data, n_clusters=3):
    """Thực hiện phân cụm K-Means"""
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    return kmeans.fit_predict(data)

def save_cluster_results(df, clusters, filename='data/processed/ket_qua_phan_cum.txt'):
    """Lưu kết quả phân cụm vào file"""
    df['Cluster'] = clusters
    # Ensure directory exists before saving
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    with open(filename, 'w', encoding='utf-8') as f:
        for group in sorted(df['Cluster'].unique()):
            f.write(f"\n{' NHÓM ' + str(group) + ' ':-^50}\n")
            for name in df[df['Cluster'] == group]['Name']:
                f.write(f"- {name}\n")

if __name__ == "__main__":
    # Test script execution
    data = load_and_preprocess_data()
    if data is not None:
        scaled_data, _ = scale_data(data)
        clusters = perform_clustering(scaled_data, n_clusters=3)
        df_raw = pd.read_csv('data/processed/result.csv', na_values=['N/a', 'NA', 'NaN'])
        save_cluster_results(df_raw, clusters)