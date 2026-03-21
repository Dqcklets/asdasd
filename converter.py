import os
from pydub import AudioSegment

def reconverter_ogg(pasta_raiz, ffmpeg_path="ffmpeg.exe"):
    """
    Converte todos os arquivos .ogg encontrados em pasta_raiz para .ogg válido,
    sobrescrevendo os arquivos originais.
    """
    # Configura o caminho do ffmpeg
    AudioSegment.converter = ffmpeg_path

    for root, dirs, files in os.walk(pasta_raiz):
        for file in files:
            if file.lower().endswith(".ogg"):
                caminho_arquivo = os.path.join(root, file)

                try:
                    # Carrega e reconverte
                    audio = AudioSegment.from_file(caminho_arquivo, format="ogg")
                    audio.export(caminho_arquivo, format="ogg")
                    print(f"Reconversão concluída: {caminho_arquivo}")
                except Exception as e:
                    print(f"Erro ao converter {caminho_arquivo}: {e}")

if __name__ == "__main__":
    # Caminho da pasta onde estão os arquivos originais
    pasta_origem = r"C:\Users\PC\AppData\Local\OpenTaiko Hub\OpenTaiko\Songs\WilliamDavi Charts\WilliamDavi-s-Charts"  # ajuste para sua pasta real

    # ffmpeg.exe deve estar na mesma pasta que este script
    ffmpeg_local = os.path.join(os.path.dirname(__file__), "ffmpeg.exe")

    reconverter_ogg(pasta_origem, ffmpeg_local)