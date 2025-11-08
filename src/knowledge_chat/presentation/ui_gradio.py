"""Gradio-based user interface for the AI Chatbot with RAG.

This UI allows users to:
1. Upload multiple text documents to build a knowledge base.
2. Chat directly with the AI assistant in a single chat window,
   which retrieves context from the vector store and provides
   referenced, context-aware answers.
"""

from typing import List

import gradio as gr
from gradio import themes

from src.knowledge_chat.application.chat_use_case import ChatUseCase
from src.knowledge_chat.application.import_files_use_case import ImportFilesUseCase
from src.knowledge_chat.domain.entities.message import Message, MessageType


class KnowledgeChatUI:
    """Gradio-based UI for document ingestion and AI chat."""

    def __init__(
        self,
        import_use_case: ImportFilesUseCase,
        chat_use_case: ChatUseCase,
    ) -> None:
        """Initialize the UI with application use cases."""
        self._import_use_case = import_use_case
        self._chat_use_case = chat_use_case
        self._messages: List[Message] = []
        self._uploaded_files: List[str] = []
        # Load existing documents from vector store on startup
        self._load_existing_documents()

    def _load_existing_documents(self) -> None:
        """Load existing documents from the vector store to display in UI."""
        try:
            existing_data = self._chat_use_case._existing_data
            if existing_data:
                # Extract unique source filenames
                sources = set()
                for doc in existing_data:
                    source = doc.get('metadata', {}).get('source', '')
                    if source:
                        # Get just the filename from the path
                        filename = source.split('/')[-1]
                        sources.add(filename)
                
                self._uploaded_files = sorted(list(sources))
        except Exception as e:
            print(f"Warning: Failed to load existing documents: {str(e)}")
            self._uploaded_files = []

    # -----------------------------------------------------
    # UI Construction
    # -----------------------------------------------------
    def create_interface(self) -> gr.Blocks:
        """Create and return the Gradio UI layout."""
        theme = themes.Soft(
            primary_hue="blue",
            secondary_hue="sky",
            neutral_hue="gray",
            font=[themes.GoogleFont("Roboto")],
        )

        with gr.Blocks(
            theme=theme,
            title="💬 Knowledge Chatbot (RAG)",
            css="""
                #title {
                    text-align: center;
                    font-size: 2em;
                    color: #2563eb;
                    margin-bottom: 10px;
                }
                #subtitle {
                    text-align: center;
                    font-size: 1.1em;
                    color: #555;
                    margin-bottom: 30px;
                }
                #delete-btn {
                    height: 88px !important;
                    min-height: 86px !important;
                    font-size: 1.1em !important;
                }
            """,
        ) as demo:
            gr.Markdown("<h1 id='title'>💬 Knowledge Chatbot</h1>")
            gr.Markdown("<p id='subtitle'>Upload documents and chat with AI — powered by RAG</p>")

            with gr.Tabs():
                # =============================================================
                # TAB 1: DOCUMENT UPLOAD
                # =============================================================
                with gr.TabItem("📁 Import Documents"):
                    gr.Markdown("### Step 1: Upload documents to build the knowledge base.")
                    file_input = gr.File(
                        file_types=[".txt", ".pdf", ".doc", ".docx"],
                        file_count="multiple",
                        label="Upload documents (.txt, .pdf, .doc, .docx):"
                    )
                    
                    # Prepare initial table data from existing files
                    initial_table_data = [[name] for name in self._uploaded_files] if self._uploaded_files else None
                    initial_status = f"ℹ️ {len(self._uploaded_files)} file(s) already in knowledge base." if self._uploaded_files else "ℹ️ _Waiting for files..._"
                    
                    import_status = gr.Markdown(initial_status)
                    
                    file_table = gr.DataFrame(
                        headers=["File Name"],
                        label="Imported Documents",
                        interactive=False,
                        value=initial_table_data,
                    )
                    
                    # Delete file section
                    with gr.Row():
                        file_dropdown = gr.Dropdown(
                            choices=self._uploaded_files,
                            label="Select files to delete (multiple selection)",
                            interactive=True,
                            multiselect=True,
                            scale=4,
                            allow_custom_value=False,
                            filterable=False,
                        )
                        delete_button = gr.Button("🗑️ Delete Selected", variant="stop", scale=1, elem_id="delete-btn")
                    
                    delete_status = gr.Markdown("")

                    def import_files(files):
                        """Handle file upload and document import."""
                        if not files:
                            return "⚠️ Please upload at least one document file.", None, gr.update(choices=self._uploaded_files)
                        try:
                            paths = [f.name for f in files]
                            new_filenames = [f.name.split("/")[-1] for f in files]
                            self._import_use_case.invoke(paths)
                            
                            # Add new files to existing list (avoid duplicates)
                            for filename in new_filenames:
                                if filename not in self._uploaded_files:
                                    self._uploaded_files.append(filename)
                            
                            # Sort for consistent display
                            self._uploaded_files.sort()
                            table_data = [[name] for name in self._uploaded_files]
                            
                            return (
                                f"✅ Successfully imported {len(paths)} file(s) into the vector store. Total: {len(self._uploaded_files)} file(s).",
                                table_data,
                                gr.update(choices=self._uploaded_files),
                            )
                        # pylint: disable=broad-exception-caught
                        except Exception as e:
                            return f"❌ Error while importing files: {str(e)}", None, gr.update(choices=self._uploaded_files)
                    
                    def delete_file(filenames):
                        """Handle file deletion from vector store."""
                        if not filenames:
                            return "⚠️ Please select at least one file to delete.", [[name] for name in self._uploaded_files], gr.update(choices=self._uploaded_files), ""
                        
                        # Convert single selection to list
                        if isinstance(filenames, str):
                            filenames = [filenames]
                        
                        try:
                            deleted_count = 0
                            for filename in filenames:
                                # Delete from vector store
                                self._import_use_case._vector_store.delete_by_source(filename)
                                
                                # Remove from list
                                if filename in self._uploaded_files:
                                    self._uploaded_files.remove(filename)
                                    deleted_count += 1
                            
                            table_data = [[name] for name in self._uploaded_files] if self._uploaded_files else None
                            status_msg = f"ℹ️ {len(self._uploaded_files)} file(s) in knowledge base." if self._uploaded_files else "ℹ️ _No files in knowledge base._"
                            
                            deleted_names = ", ".join(filenames) if len(filenames) <= 3 else f"{deleted_count} files"
                            
                            return (
                                f"✅ Successfully deleted {deleted_names} from the vector store.",
                                table_data,
                                gr.update(choices=self._uploaded_files, value=[]),
                                status_msg,
                            )
                        # pylint: disable=broad-exception-caught
                        except Exception as e:
                            return f"❌ Error while deleting files: {str(e)}", [[name] for name in self._uploaded_files], gr.update(choices=self._uploaded_files), ""

                    file_input.change(  # pylint: disable=no-member
                        fn=import_files,
                        inputs=file_input,
                        outputs=[import_status, file_table, file_dropdown],
                    )
                    
                    delete_button.click(  # pylint: disable=no-member
                        fn=delete_file,
                        inputs=file_dropdown,
                        outputs=[delete_status, file_table, file_dropdown, import_status],
                    )

                # =============================================================
                # TAB 2: CHAT INTERFACE
                # =============================================================
                with gr.TabItem("💬 Chat with AI"):
                    gr.Markdown("### Step 2: Start chatting with your AI assistant!")

                    chat_box = gr.Chatbot(
                        label="Chat Window",
                        elem_classes=["chatbox"],
                        height=500,
                        type="messages",
                    )
                    
                    # Settings row
                    with gr.Row():
                        use_ai_knowledge = gr.Checkbox(
                            label="🤖 Use AI's general knowledge (ignore imported documents)",
                            value=False,
                            info="When checked, AI answers from its training. Unchecked = use your documents (RAG mode)"
                        )

                    with gr.Row():
                        with gr.Column(scale=4):
                            user_input = gr.Textbox(
                                placeholder="Type your message (Enter to send, Shift+Enter for new line)...",
                                label="Your Message",
                                lines=1,
                                max_lines=10,
                            )
                        with gr.Column(scale=1):
                            image_input = gr.Image(
                                label="Upload Image (Optional)",
                                type="filepath",
                                height=100,
                            )

                    with gr.Row():
                        send_button = gr.Button("🚀 Send", variant="primary")
                        clear_button = gr.Button("🧹 Clear Chat", variant="secondary")

                    # ------------------ Chat Logic ------------------
                    def chat(user_message: str, image_path, history, use_ai_only):
                        """Handle user input (text + optional image) and generate AI response."""
                        if not user_message.strip() and not image_path:
                            return history, "", None, use_ai_only
                        
                        # Prepare user message
                        message_content = user_message if user_message.strip() else "[Image attached]"
                        
                        # If image is provided, add note
                        if image_path:
                            message_content += f" 🖼️ [Image: {image_path.split('/')[-1]}]"

                        self._messages.append(
                            Message(type=MessageType.USER, content=message_content)
                        )

                        try:
                            # Pass use_ai_only flag to chat use case
                            ai_message = self._chat_use_case.invoke(
                                self._messages, 
                                image_path=image_path,
                                use_ai_knowledge_only=use_ai_only
                            )
                            self._messages.append(ai_message)
                            
                            # Add mode indicator to chat
                            mode_indicator = "🤖 (AI Knowledge)" if use_ai_only else "📚 (Your Documents)"
                            
                            history.append(
                                {"role": "user", "content": "🧑‍💬 " + message_content}
                            )
                            history.append(
                                {"role": "assistant", "content": f"{mode_indicator} {ai_message.content}"}
                            )
                            return history, "", None, use_ai_only
                        # pylint: disable=broad-exception-caught
                        except Exception as e:
                            history.append(
                                {"role": "user", "content": "🧑‍💬 " + message_content}
                            )
                            history.append(
                                {"role": "assistant", "content": f"❌ Error: {str(e)}"}
                            )
                            return history, "", None, use_ai_only

                    def clear_chat():
                        """Reset the entire chat session."""
                        self._messages.clear()
                        return [], None

                    send_button.click(  # pylint: disable=no-member
                        fn=chat,
                        inputs=[user_input, image_input, chat_box, use_ai_knowledge],
                        outputs=[chat_box, user_input, image_input, use_ai_knowledge],
                    )

                    user_input.submit(  # pylint: disable=no-member
                        fn=chat,
                        inputs=[user_input, image_input, chat_box, use_ai_knowledge],
                        outputs=[chat_box, user_input, image_input, use_ai_knowledge],
                    )

                    clear_button.click(  # pylint: disable=no-member
                        fn=clear_chat,
                        inputs=None,
                        outputs=[chat_box, image_input],
                    )

        return demo
