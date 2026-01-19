
--INTEGRATION OF AWS S3 BUCKET INTO SNOWFLAKES
 use role accountadmin


 CREATE OR REPLACE STORAGE INTEGRATION aws_sf_data
 TYPE = EXTERNAL_STAGE
 STORAGE_PROVIDER = S3
 ENABLED = TRUE
 STORAGE_AWS_ROLE_ARN ='arn:aws:iam::308836506740:role/snowflakeaws_role'
 STORAGE_ALLOWED_LOCATIONS = ('s3://snowflakebucketa');

DESCRIBE INTEGRATION AWS_SF_DATA --COPY STORAGE_AWS_IAM_USER_ARN AND STORAGE_AWS_EXTERNAL_ID TO S3 BUKERT POLICY

--CREATE TARGET TABLE 
CREATE OR REPLACE TABLE SAMPLE_DATA1.PUBLIC.FRMAWSS3 (
    customer_id STRING,
    name1 STRING,
    gender STRING
);

--file format csv standard template
CREATE OR REPLACE FILE FORMAT csv_load_format
TYPE = CSV
FIELD_DELIMITER = ','
SKIP_HEADER = 1
FIELD_OPTIONALLY_ENCLOSED_BY = '"'
NULL_IF = ('\\N', 'NULL', '');

--stage data from AWS S3 bucket
CREATE OR REPLACE STAGE stg_lineItem_csv
STORAGE_INTEGRATION = aws_sf_data
URL = 's3://snowflakebucketa/ecommerce/lineitems/lineitems_csv/'
FILE_FORMAT = csv_load_format;

list @stg_lineitem_csv
-- load from stage to target 
COPY INTO FRMAWSS3
FROM @stg_lineItem_csv
FILE_FORMAT = (FORMAT_NAME = csv_load_format)
ON_ERROR = ABORT_STATEMENT;

SELECT * FROM FRMAWSS3