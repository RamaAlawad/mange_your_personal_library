import streamlit as st
import json
import os
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import plotly.express as px
from library_operations import save_library, load_library

# Configure page
st.set_page_config(
    page_title="Personal Library Manager",
    page_icon="📚",
    layout="wide"
)

# Initialize session state for library
if 'library' not in st.session_state:
    st.session_state.library = load_library()

def add_book_to_library(title, author, category):
    """Add a book to the session state library"""
    if title and author and category:
        book = {
            'title': title.strip(),
            'author': author.strip(),
            'category': category.strip()
        }
        st.session_state.library.append(book)
        return True
    return False

def main():
    # Header
    st.title("📚 Personal Library Manager")
    st.markdown("---")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", 
                               ["📖 Add Book", "📋 View Library", "📊 Analytics", "💾 Data Management"])
    
    # Display library stats in sidebar
    if st.session_state.library:
        st.sidebar.markdown("### Library Stats")
        st.sidebar.metric("Total Books", len(st.session_state.library))
        categories = len(set(book['category'] for book in st.session_state.library))
        st.sidebar.metric("Categories", categories)
    
    # Add Book Page
    if page == "📖 Add Book":
        st.header("Add a New Book")
        
        # Create form for adding books
        with st.form("add_book_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                title = st.text_input("Book Title", placeholder="Enter the book title")
                author = st.text_input("Author", placeholder="Enter the author name")
            
            with col2:
                # Get existing categories for suggestions
                existing_categories = list(set(book['category'] for book in st.session_state.library))
                category = st.selectbox("Category", 
                                      options=[""] + existing_categories + ["Other"],
                                      index=0)
                
                # If "Other" is selected, show text input
                if category == "Other":
                    category = st.text_input("Enter new category", placeholder="Enter category name")
            
            submitted = st.form_submit_button("Add Book", type="primary")
            
            if submitted:
                if add_book_to_library(title, author, category):
                    st.success(f" Successfully added '{title}' by {author}!")
                    st.rerun()
                else:
                    st.error(" Please fill in all fields!")
    
    # View Library Page
    elif page == "View Library":
        st.header("Your Library Collection")
        
        if st.session_state.library:
            # Create DataFrame for better display
            df = pd.DataFrame(st.session_state.library)
            
            # Add search functionality
            search_term = st.text_input(" Search books", placeholder="Search by title, author, or category")
            
            if search_term:
                mask = df.apply(lambda x: search_term.lower() in x.astype(str).str.lower().values, axis=1).any(axis=1)
                filtered_df = df[mask]
            else:
                filtered_df = df
            
            if not filtered_df.empty:
                st.dataframe(
                    filtered_df,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "title": st.column_config.TextColumn("Title"),
                        "author": st.column_config.TextColumn(" Author"),
                        "category": st.column_config.TextColumn(" Category"),
                    }
                )
                
                st.info(f"Showing {len(filtered_df)} of {len(df)} books")
            else:
                st.warning("No books found matching your search.")
        else:
            st.info(" Your library is empty. Add some books to get started!")
    
    # Analytics Page
    elif page == "Analytics":
        st.header("Library Analytics")
        
        if st.session_state.library:
            df = pd.DataFrame(st.session_state.library)
            
            # Category distribution
            st.subheader("Books by Category")
            category_counts = df['category'].value_counts()
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Plotly pie chart
                fig = px.pie(
                    values=category_counts.values, 
                    names=category_counts.index,
                    title="Category Distribution"
                )
                fig.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.subheader("Category Breakdown")
                for category, count in category_counts.items():
                    st.metric(category, count)
            
            # Author statistics
            st.subheader("Authors")
            author_counts = df['author'].value_counts().head(10)
            
            if len(author_counts) > 0:
                fig_bar = px.bar(
                    x=author_counts.values,
                    y=author_counts.index,
                    orientation='h',
                    title="Top Authors (by number of books)",
                    labels={'x': 'Number of Books', 'y': 'Authors'}
                )
                fig_bar.update_layout(yaxis={'categoryorder':'total ascending'})
                st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.info("📈 Add some books to see analytics!")
    
    # Data Management Page
    elif page == "💾 Data Management":
        st.header("Data Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Save Library")
            if st.button("💾 Save to JSON", type="primary"):
                try:
                    save_library(st.session_state.library)
                    st.success(" Library saved successfully!")
                except Exception as e:
                    st.error(f"Error saving library: {e}")
        
        with col2:
            st.subheader("Load Library")
            if st.button(" Load from JSON"):
                try:
                    st.session_state.library = load_library()
                    st.success(" Library loaded successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f" Error loading library: {e}")
        
        # Export options
        st.markdown("---")
        st.subheader("Export Options")
        
        if st.session_state.library:
            df = pd.DataFrame(st.session_state.library)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                csv = df.to_csv(index=False)
                st.download_button(
                    label=" Download as CSV",
                    data=csv,
                    file_name="library.csv",
                    mime="text/csv"
                )
            
            with col2:
                json_str = json.dumps(st.session_state.library, indent=2)
                st.download_button(
                    label=" Download as JSON",
                    data=json_str,
                    file_name="library.json",
                    mime="application/json"
                )
            
            with col3:
                # Excel export (requires openpyxl)
                try:
                    from io import BytesIO
                    excel_buffer = BytesIO()
                    with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                        df.to_excel(writer, sheet_name='Library', index=False)
                    
                    st.download_button(
                        label="Download as Excel",
                        data=excel_buffer.getvalue(),
                        file_name="library.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                except ImportError:
                    st.info("Install openpyxl for Excel export: pip install openpyxl")
        
        # Clear library option
        st.markdown("---")
        st.subheader("Danger Zone")
        if st.button(" Clear All Books", type="secondary"):
            if st.session_state.get('confirm_clear', False):
                st.session_state.library = []
                st.session_state.confirm_clear = False
                st.success(" Library cleared!")
                st.rerun()
            else:
                st.session_state.confirm_clear = True
                st.warning("Click again to confirm clearing all books!")

if __name__ == "__main__":
    main()