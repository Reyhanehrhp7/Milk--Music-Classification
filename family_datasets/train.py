#for family 
python predictRey.py train --csv beatsdataset_with_families.csv --label-col family --model-out artifacts/family_model.joblib --encoder-out artifacts/family_encoder.joblib  --model-kind logreg


#for subgenre
python predictRey.py train --csv family_datasets/beatsdataset_house.csv --label-col class --model-out artifacts/house_model.joblib --encoder-out artifacts/house_encoder.joblib
python predictRey.py train --csv family_datasets/beatsdataset_bass.csv --label-col genre --model-out artifacts/bass_model.joblib --encoder-out artifacts/bass_encoder.joblib
python predictRey.py train --csv family_datasets/beatsdataset_otherelectronic.csv --label-col genre --model-out artifacts/otherelectronic_model.joblib --encoder-out artifacts/otherelectronic_encoder.joblib
python predictRey.py train --csv family_datasets/beatsdataset_hard.csv --label-col genre --model-out artifacts/hard_model.joblib --encoder-out artifacts/hard_encoder.joblib
python predictRey.py train --csv family_datasets/beatsdataset_nonEDM.csv --label-col genre --model-out artifacts/nonEDM_model.joblib --encoder-out artifacts/nonEDM_encoder.joblib
python predictRey.py train --csv family_datasets/beatsdataset_trance.csv --label-col genre --model-out artifacts/trance_model.joblib --encoder-out artifacts/trance_encoder.joblib

