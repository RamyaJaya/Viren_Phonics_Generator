### Steps to generate a worksheet 
1. Generate the template (run it only when structure of template changes) \
   &emsp;&emsp; python3 tools/build_gold_master_v1.1.py \
   &emsp;&emsp; (generates the svg template - Gold_Master_v1.2.svg)
3. Upload svg images to assets folder (example: blend "at" , cat.svg, bat.svg, hat.svg, mat.svg)
4. Update the "words" in the phonics_generator_v1.py file
5. Generate the worksheet \
     &emsp; python3 generator/phonics_generator_v1.py
<img width="541" height="771" alt="image" src="https://github.com/user-attachments/assets/4abf1e50-0f49-46f7-93b5-4c29c2087637" />
