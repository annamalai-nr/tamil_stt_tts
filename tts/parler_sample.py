import torch
import soundfile as sf
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
from tts.utils import load_config, get_device


def generate_tamil_speech(config):
    """Generate Tamil speech from text using ParlerTTS."""
    parler_config = config['models']['parler_tts']
    device = get_device(parler_config['device'])
    
    # Load model and tokenizers
    model = ParlerTTSForConditionalGeneration.from_pretrained(
        parler_config['model_name']
    ).to(device)
    
    text_tokenizer = AutoTokenizer.from_pretrained(parler_config['model_name'])
    desc_tokenizer = AutoTokenizer.from_pretrained(
        model.config.text_encoder._name_or_path
    )
    
    # Tokenize inputs
    desc_tokens = desc_tokenizer(
        parler_config['description'], 
        return_tensors="pt"
    ).to(device)
    text_tokens = text_tokenizer(
        config['text'], 
        return_tensors="pt"
    ).input_ids.to(device)
    
    # Generate speech
    audio = model.generate(
        **desc_tokens,
        prompt_input_ids=text_tokens
    )
    
    # Save audio file
    output_file = config['output']['file']
    sf.write(
        output_file,
        audio.cpu().numpy().squeeze(),
        model.config.sampling_rate
    )
    
    print(f"Generated speech saved to: {output_file}")


if __name__ == "__main__":
    config = load_config()
    # Set output file for parler model
    config['output']['file'] = config['output']['parler_tts']
    generate_tamil_speech(config)