import mysql.connector
import pandas as pd

mydb = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Sayakuat12!',
    database = 'Student_Score'
)

mycursor = mydb.cursor()

# Query terakhir yang dijalankan di Workbench
query = '''
select A.Student_Id, A. First_Name, A.Last_Name, A.Gender,
	B.Class_Code, B.Class_Name,
	C.Math, C.Physics, C.Chemistry, C.Biology
from Student A
left join Student_Class D on A.Student_Id = D.Student_Id
left join Class B on D.Class_Code = B.Class_Code
left join Subjects_Score C on A.Student_Id = C.Student_Id
'''

# Menjalankan query terakhir di Workbench
mycursor.execute(query)

result = mycursor.fetchall()

# Ubah menjadi DataFrame
df = pd.DataFrame(result, columns = mycursor.column_names)
print(df.head())

df.info()

# Mengubah tipe data pada kolom tertentu
df[['Class_Code', 'Class_Name']] = df[['Class_Code', 'Class_Name']].astype('category')
df.info()

df.isna().sum()

# Statistik deskriptif untuk tipe data numerik di dataframe
df.describe()

# Fungsi untuk menampilkan data nilai siswa

def menampilkan_score():
  print('Daftar Nilai Science Student\n')
  print(df)

# Fungsi untuk menampilkan data berdasarkan kode kelas

def menampilkan_data_kelas_tertentu():
    while True:
        print('\n=== Pilih Kode Kelas ===')
        print('1. USA')
        print('2. JPN')
        print('3. INA')
        print('4. EXIT')

        pilihan = input('Masukkan pilihan (1-4): ')

        if pilihan == '1':
            pilih_kelas = 'USA'
        elif pilihan == '2':
            pilih_kelas = 'JPN'
        elif pilihan == '3':
            pilih_kelas = 'INA'
        elif pilihan == '4':
            print('Keluar dari program.')
            break
        else:
            print('Pilihan tidak valid. Coba lagi.')
            continue

        filtered_df = df[df['Class_Code'] == pilih_kelas]

        if filtered_df.empty:
            print(f'Tidak ada data untuk kode kelas: {pilih_kelas}')
        else:
            print(f'\nDaftar Nilai Science Student - Class {pilih_kelas}')
            print(filtered_df)

# Fungsi untuk menambahkan daftar dan nilai siswa baru

def menambahkan_score():
  global df

  while True:
    Student_ID = int(input('Masukan Student ID :'))
    if Student_ID in df['Student_Id'].values:
      print('Student ID yang Anda masukan sudah ada')
    else:
      break

  Nama_Depan = input('Nama Depan Student :')
  Nama_Belakang = input('Nama Belakang Student :')
  Jenis_Kelamin = input('Jenis Kelamin :')
  Kode_Kelas = input('Kode Kelas :')
  Nama_Kelas = input('Nama Kelas :')
  Nilai_Matematika = int(input('Nilai Matematika :'))
  Nilai_Fisika = int(input('Nilai Fisika :'))
  Nilai_Kimia = int(input('Nilai Kimia :'))
  Nilai_Biologi = int(input('Nilai Biologi :'))

  new_student = pd.DataFrame([{
      'Student_Id' : Student_ID,
      'First_Name' : Nama_Depan,
      'Last_Name' : Nama_Belakang,
      'Gender' : Jenis_Kelamin,
      'Class_Code' : Kode_Kelas,
      'Class_Name' : Nama_Kelas,
      'Math' : Nilai_Matematika,
      'Physics' : Nilai_Fisika,
      'Chemistry' : Nilai_Kimia,
      'Biology' : Nilai_Biologi
  }])
  df = pd.concat([df, new_student], ignore_index=True)
  menampilkan_score()

# Statistik nilai setiap subject min, max, avg dari seluruh kelas dan siswa

subjects = ["Math", "Physics", "Chemistry", "Biology"]

def statistik_nilai():

    while True:
        # Menu pilihan
        print("\nPilih subject untuk analisis:")
        print("1. Math")
        print("2. Physics")
        print("3. Chemistry")
        print("4. Biology")
        print("5. Semua subject")
        print("6. Kembali ke menu utama")

        try:
            nomor = int(input("Masukkan pilihan (1-6): "))
        except ValueError:
            print("Input harus berupa angka 1-6. Coba lagi.\n")
            continue

        # Nomor 1–4: Tampilkan statistik untuk satu mata pelajaran
        if nomor in [1, 2, 3, 4]:
            subject = subjects[nomor - 1]
            min_val = df[subject].min()
            max_val = df[subject].max()
            avg_val = df[subject].mean()

            print(f"\nStatistik Nilai {subject}:")
            print(f"- Minimum: {min_val}")
            print(f"- Maksimum: {max_val}")
            print(f"- Rata-rata: {avg_val:.2f}")

        # Nomor 5: Tampilkan statistik semua mata pelajaran
        elif nomor == 5:
            for subject in subjects:
                min_val = df[subject].min()
                max_val = df[subject].max()
                avg_val = df[subject].mean()

                print(f"\nStatistik Nilai {subject}:")
                print(f"- Minimum: {min_val}")
                print(f"- Maksimum: {max_val}")
                print(f"- Rata-rata: {avg_val:.2f}")

            df['Average_Score'] = df[subjects].mean(axis=1)
            avg_score_class = df.groupby('Class_Code')['Average_Score'].mean()
            print("\n Rata-rata seluruh nilai per kelas: ")
            
        elif nomor == 6:
            break

        else:
            print("Pilihan tidak valid! Masukkan angka 1-6.\n")

# Library untuk Data Visualization
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm

from scipy.stats import kstest, shapiro, normaltest
from statsmodels.stats.diagnostic import lilliefors

plt.ion()

# Membuat fungsi untuk menampilkan distribusi nilai setiap mata pelajaran

def dist_setiap_subject(df):

  plt.figure(figsize=(12, 8))

  for i, subject in enumerate(subjects, 1):
    plt.subplot(2,2,i)
    sns.histplot(df[subject], kde=True, bins=10, color="skyblue")
    plt.title(f"Distribusi Nilai {subject}")

  plt.tight_layout()
  plt.show()

# Membuat fungsi untuk menampilkan distribusi rata-rata nilai siswa secara keseluruhan

def avg_student_score(df):
    
    print("Distribusi statistik rata-rata nilai student:")
    print(f"- Minimum: {df['Average_Score'].min():.2f}")
    print(f"- Maksimum: {df['Average_Score'].max():.2f}")
    print(f"- Rata-rata: {df['Average_Score'].mean():.2f} \n")

    plt.figure(figsize=(10,6))
    sns.histplot(df['Average_Score'], kde=True, bins=10, color="g")
    plt.title('Distribusi Rata-rata Nilai Student')
    plt.xlabel('Rata-rata Nilai')
    plt.ylabel('Jumlah Student')
    plt.show(block=False)

# Fungsi untuk menampilkan perbandingan rata-rata nilai di setiap kelas

def class_vs_subject(df):

    class_code = input("Masukan kode kelas yang ingin Anda analisis (JPN, USA, INA): ")

    df_class = df[df["Class_Code"] == class_code]

    avg_class = df_class[subjects].mean()
    avg_overall = df[subjects].mean()

    plt.figure(figsize=(8,6))
    x = range(len(subjects))
    plt.bar(x, avg_overall, width=0.4, label="Overall Avg", color='blue')
    plt.bar([i+0.4 for i in x], avg_class, width=0.4, label=f"{class_code} Avg", color='skyblue')

    plt.xticks([i+0.2 for i in x], subjects)
    plt.title(f"Comparison of {class_code} vs Overall Average per Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Score")
    plt.legend()
    plt.show(block=False)


# Menu utama portal penilaian siswa kursus science

while True:
  menu = input('''
  Portal Penilaian Siswa Kursus Science

  Berikut menu yang dapat kamu akses untuk menganalisis nilai siswa:

  1. Lihat nilai seluruh siswa dari berbagai kelas
  2. Data statistik per subject atau keseluruhan
  3. Distribusi nilai setiap subject
  4. Tambahkan data siswa baru ke dalam kelas
  5. Keluar dari portal

  Silakan pilih menu yang ingin kamu akses: ''')
  if menu == '1':
    menampilkan_score()
  elif menu == '2':
    statistik_nilai()
  elif menu == '3':
    print('''\n Dafftar distribusi nilai yang dapati dilihat: 
    1. Distribusi nilai setiap subject
    2. Distribusi rata-rata nilai student secara keseluruhan
    3. Distribusi rata-rata nilai student per kelas
    4. Kembali ke menu utama
    ''')
    print('\n Pilih nilai statistik yang ingin Kamu lihat: ')
    while True:
      dist = input('Masukan pilihan (1/2/3): ')
      if dist == '1':
        dist_setiap_subject(df)
        
      elif dist == '2':
        avg_student_score(df)
        
      elif dist == '3':
        class_vs_subject(df)
        
      elif dist == '4':
         break
  elif menu == '4':
    menambahkan_score()
  elif menu == '5':
    print('Terima kasih telah menggunakan portal ini. Sampai1 jumpa!')
    break
  else:
    print('Pilihan tidak valid. Silakan coba lagi.')