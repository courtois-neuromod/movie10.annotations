import argparse
import glob
import json
from pathlib import Path


def get_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--in_path",
        required=True,
        type=str,
        help="path to input directory w unformatted .json transcripts",
    )
    parser.add_argument(
        "--out_path",
        required=True,
        type=str,
        help="path to output directory",
    )
    return parser.parse_args()


def format_transcripts(
    in_path: str,
    out_path: str,
) -> None:
    """
    Produces timeseries of video frame annotations aligned
    with vjepa embeddings to identify on-screen THINGS images.

    Exports THINGS image and category numbers as timeseries with
    time bins of 1.49s duration to sync with the fMRI sampling rate (TR).

    Parameter
    ----------
    subject:
        Individual subject identifier (two digit number, e.g., "01").

    Output
    ----------
        The following output files are created:
        - **{out_path}/sub-{subject}_task-things_desc-perTR_annotation.h5**
        Timeseries of image number and category, nested per session and
        run for a given subject.
        - **{out_path}/nr2labels.json** Lookup table mapping image numbers
        to image labels, and image category numbers to image category names.
    """
    for mvie in ["bourne", "figures", "life", "wolf"]:
        tr_list = sorted(glob.glob(
            f"{in_path}/movie10_{mvie}*_aa.json",
        ))

        for tr_path in tr_list:
            with open(tr_path, 'r') as file:
                tr_dict = json.load(file)

            clean_dict = {
                "transcript": tr_dict['results']['channels'][0]['alternatives'][0]['transcript'],
                "words": tr_dict['results']['channels'][0]['alternatives'][0]['words'],
            }
            
            Path(f"{out_path}/{mvie}/").mkdir(
                parents=True, exist_ok=True)
            seg_name = Path(tr_path).name.split('_')[1]
            out_file = Path(
                f"{out_path}/{mvie}/movie10_{seg_name}_model-AA_transcript.json"
            )
            with open(out_file, "w") as file:
                json.dump(clean_dict, file, indent=4)

if __name__ == "__main__":
    """."""
    args = get_arguments()
    format_transcripts(args.in_path, args.out_path)