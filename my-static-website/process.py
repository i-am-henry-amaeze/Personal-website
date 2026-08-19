# aws s3 mb s3://my-static-website-831340-bucket --region us-east-1
# aws s3 ls
# aws s3 cp index.html s3://my-static-website-831340-bucket/
# aws s3 ls s3://my-static-website-831340-bucket/
# aws s3api put-public-access-block \
#    --bucket my-static-website-831340-bucket \
#    --public-access-block-configuration 
#    "BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=false,RestrictPublicBuckets=false"
   
# aws s3api put-bucket-policy \
#    --bucket my-static-website-831340-bucket \ 
#    --policy file://policy.json  
   
# echo http://my-static-website-831340-bucket.s3-website-us-east-1.amazonaws.com
# aws s3 sync . s3://my-static-website-831340-bucket/
    
   