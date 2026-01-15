import boto3


s3 = boto3.resource(
    's3',
    endpoint_url='http://localhost:9000/',
    aws_access_key_id='minioadmin',
    aws_secret_access_key='minioadmin',
    region_name="us-east-1"
)

#Name of bucket
bucket_name = 'alex-bucket'


#Создаем bucket
# s3.create_bucket(Bucket=bucket_name)

# Проверяем существование bucket если не создаем
if not any(b.name == bucket_name for b in s3.buckets.all()):
    s3.create_bucket(Bucket=bucket_name)
else:
    print(f"Ведро '{bucket_name}' уже существует.")

# Удаляем пустую bucket
# response = s3.Bucket(bucket_name).delete()

#Загружаем файл в bucket
s3.Bucket(bucket_name).upload_file('qwe1.jpg', 'qwe1.jpg')

#Загружаем список файлов из bucket
print(f"Список файлов в  {bucket_name}:")
for obj in s3.Bucket(bucket_name).objects.all():
    print(obj.key)


#Загружаем файл с сервера
s3.Bucket(bucket_name).download_file('qwe1.jpg', 'download_qwe1.jpg')

s3.Bucket(bucket_name).download_file('screnshot.png', 'download_screnshot.png')
