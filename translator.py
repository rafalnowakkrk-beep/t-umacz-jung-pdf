#!/usr/bin/env python3
"""
Jung PDF Translator
Translates English PDF documents to Polish using Claude API
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import PyPDF2
from anthropic import Anthropic
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# Load environment variables
load_dotenv()

class JungPDFTranslator:
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables. Please set it in .env file")
        
        self.client = Anthropic()
        self.conversation_history = []
        
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF file"""
        print(f"📄 Extracting text from: {pdf_path}")
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                
                for page_num, page in enumerate(pdf_reader.pages, 1):
                    print(f"   Processing page {page_num}/{len(pdf_reader.pages)}")
                    text += page.extract_text() + "\n"
                
            print(f"✅ Extracted {len(text)} characters from PDF")
            return text
            
        except FileNotFoundError:
            print(f"❌ Error: PDF file '{pdf_path}' not found")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error extracting PDF: {e}")
            sys.exit(1)
    
    def translate_text(self, text: str, chunk_size: int = 8000) -> str:
        """Translate text from English to Polish using Claude API with streaming"""
        print(f"\n🔄 Translating text to Polish...")
        print(f"   Text length: {len(text)} characters")
        
        # Split text into chunks if too long
        chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
        translated_chunks = []
        
        system_prompt = """You are an expert translator specializing in Jungian psychology and analytical psychology texts.
Your task is to translate English text to Polish with high precision, maintaining:
- Technical terminology accuracy
- Psychological concepts integrity
- Poetic and philosophical nuances
- Original meaning and context

Provide only the translated text without any explanations or comments."""
        
        for i, chunk in enumerate(chunks, 1):
            print(f"   Translating chunk {i}/{len(chunks)}...")
            
            try:
                # Add user message to history
                self.conversation_history.append({
                    "role": "user",
                    "content": f"Please translate this text to Polish:\n\n{chunk}"
                })
                
                # Get translation from Claude
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=16000,
                    system=system_prompt,
                    messages=self.conversation_history
                )
                
                translated_chunk = response.content[0].text
                
                # Add assistant response to history for context
                self.conversation_history.append({
                    "role": "assistant",
                    "content": translated_chunk
                })
                
                translated_chunks.append(translated_chunk)
                
            except Exception as e:
                print(f"❌ Error during translation: {e}")
                sys.exit(1)
        
        translated_text = "\n".join(translated_chunks)
        print(f"✅ Translation complete! ({len(translated_text)} characters)")
        
        return translated_text
    
    def save_to_docx(self, text: str, output_path: str):
        """Save translated text to DOCX file"""
        print(f"\n💾 Saving to Word document: {output_path}")
        
        try:
            doc = Document()
            
            # Add title
            title = doc.add_heading('Tłumaczenie z angielskiego na polski', 0)
            title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            
            # Add metadata
            info_para = doc.add_paragraph()
            info_para.add_run("Tłumaczenie wykonane przez: ").bold = True
            info_para.add_run("Jung PDF Translator (Claude API)")
            
            # Add some spacing
            doc.add_paragraph()
            
            # Add translated text with proper formatting
            for paragraph_text in text.split('\n'):
                if paragraph_text.strip():
                    para = doc.add_paragraph(paragraph_text)
                    para.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
                    # Set font
                    for run in para.runs:
                        run.font.name = 'Calibri'
                        run.font.size = Pt(11)
            
            # Save document
            doc.save(output_path)
            print(f"✅ Document saved successfully!")
            
        except Exception as e:
            print(f"❌ Error saving document: {e}")
            sys.exit(1)
    
    def translate_pdf(self, pdf_path: str, output_path: str = None):
        """Main method to translate PDF file"""
        # Validate input file
        if not os.path.exists(pdf_path):
            print(f"❌ Error: File '{pdf_path}' does not exist")
            sys.exit(1)
        
        # Generate output path if not provided
        if output_path is None:
            base_name = Path(pdf_path).stem
            output_path = f"{base_name}_tłumaczenie.docx"
        
        # Extract text
        text = self.extract_text_from_pdf(pdf_path)
        
        if not text.strip():
            print("❌ Error: No text extracted from PDF")
            sys.exit(1)
        
        # Translate text
        translated_text = self.translate_text(text)
        
        # Save to DOCX
        self.save_to_docx(translated_text, output_path)
        
        print(f"\n🎉 Translation complete!")
        print(f"📁 Output file: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python translator.py <pdf_file> [output_file.docx]")
        print("\nExample:")
        print("  python translator.py document.pdf")
        print("  python translator.py document.pdf my_translation.docx")
        sys.exit(1)
    
    pdf_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    translator = JungPDFTranslator()
    translator.translate_pdf(pdf_file, output_file)


if __name__ == "__main__":
    main()