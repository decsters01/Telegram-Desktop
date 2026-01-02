import os
import sys
import fitz  # PyMuPDF

def convert_pdfs_to_images(zoom_level=3.0):
    """
    Converte todos os PDFs do diretório atual em imagens JPEG de alta definição.
    
    Args:
        zoom_level (float): Fator de escala para a resolução da imagem. 
                            2.0 = 144 DPI, 3.0 = 216 DPI (aprox).
    """
    
    # Obtém o diretório onde o script está sendo executado
    current_dir = os.getcwd()
    print(f"Iniciando conversão no diretório: {current_dir}")
    
    # Lista todos os arquivos PDF
    pdf_files = [f for f in os.listdir(current_dir) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print("Nenhum arquivo PDF encontrado neste diretório.")
        return

    print(f"Encontrados {len(pdf_files)} arquivos PDF.")

    for pdf_file in pdf_files:
        try:
            # Nome base sem extensão
            base_name = os.path.splitext(pdf_file)[0]
            
            # Cria diretório específico para este PDF
            output_dir = os.path.join(current_dir, base_name)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
                print(f"Diretório criado: {output_dir}")
            
            print(f"Processando: {pdf_file} ...")
            
            # Abre o PDF
            doc = fitz.open(os.path.join(current_dir, pdf_file))
            
            # Matriz de transformação para alta resolução
            mat = fitz.Matrix(zoom_level, zoom_level)
            
            for page_num, page in enumerate(doc):
                # O usuário pediu: nome_do_pdf_numero.jpg (ex: atitude_1.jpg)
                # Adicionamos +1 pois enum começa em 0
                image_filename = f"{base_name}_{page_num + 1}.jpg"
                image_path = os.path.join(output_dir, image_filename)
                
                # Renderiza a página em uma imagem (pixmap)
                pix = page.get_pixmap(matrix=mat)
                
                # Salva como JPEG
                pix.save(image_path)
                
            print(f"  -> Concluído! {len(doc)} páginas salvas em '{base_name}/'")
            
            doc.close()
            
        except Exception as e:
            print(f"Erro ao processar {pdf_file}: {e}")

    print("\nProcesso finalizado!")

if __name__ == "__main__":
    # Permite passar o nível de zoom via argumento opcional, padrão é 3.0 (Alta Definição)
    zoom = 3.0
    if len(sys.argv) > 1:
        try:
            zoom = float(sys.argv[1])
        except ValueError:
            print("Argumento de zoom inválido. Usando padrão 3.0")
            
    convert_pdfs_to_images(zoom)
