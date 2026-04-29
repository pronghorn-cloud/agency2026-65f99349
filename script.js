document.addEventListener('DOMContentLoaded', () => {
    const schemaContainer = document.getElementById('schema-container');

    fetch('http://127.0.0.1:5000/api/schema') // Assuming Flask runs on default port
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(schema => {
            renderSchema(schema);
        })
        .catch(error => {
            console.error('Error loading schema:', error);
            schemaContainer.innerHTML = `<p style="color: red;">Failed to load schema: ${error.message}</p>`;
        });

    function renderSchema(schema) {
        schemaContainer.innerHTML = ''; // Clear 'Loading schema...' message

        if (!schema || !schema.tables || schema.tables.length === 0) {
            schemaContainer.innerHTML = '<p>No schema information available.</p>';
            return;
        }

        schema.tables.forEach(table => {
            const tableDiv = document.createElement('div');
            tableDiv.classList.add('database-table');

            const tableTitle = document.createElement('h2');
            tableTitle.textContent = table.name;
            tableDiv.appendChild(tableTitle);

            const columnList = document.createElement('ul');
            table.columns.forEach(column => {
                const listItem = document.createElement('li');
                let columnDetails = `<span class="column-name">${column.name}</span>: <span class="column-type">${column.type}</span>`;
                if (column.primary_key) {
                    columnDetails += ' <span class="column-constraint">(PK)</span>';
                }
                if (!column.nullable) {
                    columnDetails += ' <span class="column-constraint">(NOT NULL)</span>';
                }
                listItem.innerHTML = columnDetails;
                columnList.appendChild(listItem);
            });
            tableDiv.appendChild(columnList);
            schemaContainer.appendChild(tableDiv);
        });
    }
});
