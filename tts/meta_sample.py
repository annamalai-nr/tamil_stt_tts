import torch
import scipy
from transformers import VitsModel, AutoTokenizer
from tts.utils import load_config, get_device


def generate_tamil_speech(config):
    """Generate Tamil speech from text using Meta's MMS-TTS model."""
    mms_config = config['models']['mms_tts']
    device = get_device(mms_config['device'])
    
    # Load model and tokenizer
    model = VitsModel.from_pretrained(mms_config['model_name']).to(device)
    tokenizer = AutoTokenizer.from_pretrained(mms_config['model_name'])
    
    # Tokenize input text
    inputs = tokenizer(config['text'], return_tensors="pt").to(device)
    
    # Generate speech waveform
    with torch.no_grad():
        output = model(**inputs).waveform
    
    # Save audio file
    output_file = config['output']['file']
    scipy.io.wavfile.write(
        output_file,
        rate=model.config.sampling_rate,
        data=output.cpu().numpy().squeeze()
    )
    
    print(f"Generated speech saved to: {output_file}")


if __name__ == "__main__":
    config = load_config()
    # Set output file for meta model
    config['output']['file'] = config['output']['mms_tts']
    generate_tamil_speech(config)
