#!/usr/bin/env node
/**
 * Odoo MCP Server
 * 
 * Model Context Protocol server for Odoo ERP integration.
 * Provides tools for invoice management, revenue tracking, and customer management.
 * 
 * Environment Variables:
 * - ODOO_URL: Odoo server URL (e.g., https://mycompany.odoo.com)
 * - ODOO_DB: Odoo database name
 * - ODOO_USER: Odoo user email
 * - ODOO_PASS: Odoo user password or API key
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";

// Configuration from environment
const ODOO_URL = process.env.ODOO_URL || "http://localhost:8069";
const ODOO_DB = process.env.ODOO_DB || "odoo";
const ODOO_USER = process.env.ODOO_USER || "";
const ODOO_PASS = process.env.ODOO_PASS || "";

/**
 * Odoo JSON-RPC Client
 */
class OdooClient {
  constructor(url, db, username, password) {
    this.url = url;
    this.db = db;
    this.username = username;
    this.password = password;
    this.uid = null;
  }

  /**
   * Authenticate with Odoo
   */
  async authenticate() {
    try {
      const response = await this.jsonrpc('/web/session/authenticate', {
        db: this.db,
        login: this.username,
        password: this.password,
      });

      if (response.result && response.result.uid) {
        this.uid = response.result.uid;
        return true;
      }
      return false;
    } catch (error) {
      console.error('Odoo authentication failed:', error);
      return false;
    }
  }

  /**
   * Make JSON-RPC call to Odoo
   */
  async jsonrpc(endpoint, params) {
    const url = `${this.url}${endpoint}`;
    
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        jsonrpc: '2.0',
        method: 'call',
        params: params,
        id: Math.floor(Math.random() * 1000000),
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  }

  /**
   * Execute Odoo model method
   */
  async execute(model, method, args = [], kwargs = {}) {
    if (!this.uid) {
      await this.authenticate();
    }

    const response = await this.jsonrpc('/web/dataset/call', {
      model: model,
      method: method,
      args: args,
      kwargs: {
        ...kwargs,
        context: {
          ...kwargs.context,
          uid: this.uid,
          db: this.db,
        },
      },
    });

    if (response.error) {
      throw new Error(response.error.data?.message || response.error.message);
    }

    return response.result;
  }

  /**
   * Search and read records
   */
  async searchRead(model, domain = [], fields = [], limit = 80) {
    return await this.execute(model, 'search_read', [domain], {
      fields: fields,
      limit: limit,
    });
  }

  /**
   * Create a record
   */
  async create(model, values) {
    return await this.execute(model, 'create', [values]);
  }

  /**
   * Write to a record
   */
  async write(model, id, values) {
    return await this.execute(model, 'write', [id, values]);
  }

  /**
   * Delete a record
   */
  async unlink(model, id) {
    return await this.execute(model, 'unlink', [id]);
  }
}

// Initialize Odoo client
const odooClient = new OdooClient(ODOO_URL, ODOO_DB, ODOO_USER, ODOO_PASS);

/**
 * MCP Server Definition
 */
const server = new Server(
  {
    name: "odoo-mcp",
    version: "1.0.0",
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// List available tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "create_invoice",
        description: "Create a new invoice in Odoo Accounting",
        inputSchema: {
          type: "object",
          properties: {
            partner_id: {
              type: "number",
              description: "Customer ID (or provide partner_name to create/find)",
            },
            partner_name: {
              type: "string",
              description: "Customer name (used if partner_id not provided)",
            },
            invoice_date: {
              type: "string",
              description: "Invoice date (YYYY-MM-DD)",
            },
            due_date: {
              type: "string",
              description: "Payment due date (YYYY-MM-DD)",
            },
            lines: {
              type: "array",
              description: "Invoice line items",
              items: {
                type: "object",
                properties: {
                  name: { type: "string", description: "Line description" },
                  quantity: { type: "number", description: "Quantity" },
                  price_unit: { type: "number", description: "Unit price" },
                },
                required: ["name", "quantity", "price_unit"],
              },
            },
          },
          required: ["lines"],
        },
      },
      {
        name: "list_invoices",
        description: "List invoices from Odoo with optional filters",
        inputSchema: {
          type: "object",
          properties: {
            state: {
              type: "string",
              description: "Filter by state: draft, posted, paid, cancel",
              enum: ["draft", "posted", "paid", "cancel"],
            },
            partner_id: {
              type: "number",
              description: "Filter by customer ID",
            },
            limit: {
              type: "number",
              description: "Maximum number of invoices to return",
              default: 80,
            },
          },
        },
      },
      {
        name: "get_invoice",
        description: "Get details of a specific invoice by ID or name",
        inputSchema: {
          type: "object",
          properties: {
            invoice_id: {
              type: "number",
              description: "Invoice ID",
            },
            invoice_name: {
              type: "string",
              description: "Invoice name/number (e.g., INV/2026/001)",
            },
          },
        },
      },
      {
        name: "get_revenue",
        description: "Get revenue statistics from Odoo",
        inputSchema: {
          type: "object",
          properties: {
            date_from: {
              type: "string",
              description: "Start date (YYYY-MM-DD)",
            },
            date_to: {
              type: "string",
              description: "End date (YYYY-MM-DD)",
            },
          },
        },
      },
      {
        name: "create_customer",
        description: "Create a new customer in Odoo",
        inputSchema: {
          type: "object",
          properties: {
            name: {
              type: "string",
              description: "Customer name",
            },
            email: {
              type: "string",
              description: "Customer email",
            },
            phone: {
              type: "string",
              description: "Customer phone",
            },
            street: {
              type: "string",
              description: "Street address",
            },
            city: {
              type: "string",
              description: "City",
            },
            country: {
              type: "string",
              description: "Country name",
            },
          },
          required: ["name"],
        },
      },
      {
        name: "validate_invoice",
        description: "Validate/post a draft invoice",
        inputSchema: {
          type: "object",
          properties: {
            invoice_id: {
              type: "number",
              description: "Invoice ID to validate",
            },
          },
          required: ["invoice_id"],
        },
      },
      {
        name: "register_payment",
        description: "Register a payment for an invoice",
        inputSchema: {
          type: "object",
          properties: {
            invoice_id: {
              type: "number",
              description: "Invoice ID",
            },
            amount: {
              type: "number",
              description: "Payment amount",
            },
            payment_date: {
              type: "string",
              description: "Payment date (YYYY-MM-DD)",
            },
            payment_method: {
              type: "string",
              description: "Payment method (e.g., 'bank_transfer', 'check', 'cash')",
            },
          },
          required: ["invoice_id", "amount"],
        },
      },
    ],
  };
});

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  try {
    // Ensure authenticated
    if (!odooClient.uid) {
      const authenticated = await odooClient.authenticate();
      if (!authenticated) {
        return {
          content: [
            {
              type: "text",
              text: "Failed to authenticate with Odoo. Check ODOO_URL, ODOO_DB, ODOO_USER, ODOO_PASS environment variables.",
            },
          ],
          isError: true,
        };
      }
    }

    switch (name) {
      case "create_invoice":
        return await handleCreateInvoice(args);
      
      case "list_invoices":
        return await handleListInvoices(args);
      
      case "get_invoice":
        return await handleGetInvoice(args);
      
      case "get_revenue":
        return await handleGetRevenue(args);
      
      case "create_customer":
        return await handleCreateCustomer(args);
      
      case "validate_invoice":
        return await handleValidateInvoice(args);
      
      case "register_payment":
        return await handleRegisterPayment(args);
      
      default:
        return {
          content: [{ type: "text", text: `Unknown tool: ${name}` }],
          isError: true,
        };
    }
  } catch (error) {
    return {
      content: [{ type: "text", text: `Error: ${error.message}` }],
      isError: true,
    };
  }
});

/**
 * Tool Handlers
 */

async function handleCreateInvoice(args) {
  const { partner_id, partner_name, invoice_date, due_date, lines } = args;

  // Find or create partner
  let partnerId = partner_id;
  if (!partnerId && partner_name) {
    const partners = await odooClient.searchRead(
      'res.partner',
      [['name', '=', partner_name]],
      ['id'],
      1
    );
    
    if (partners && partners.length > 0) {
      partnerId = partners[0].id;
    } else {
      // Create new partner
      const newPartner = await odooClient.create('res.partner', {
        name: partner_name,
      });
      partnerId = newPartner;
    }
  }

  if (!partnerId) {
    throw new Error("Customer not found. Provide partner_id or partner_name");
  }

  // Prepare invoice lines
  const invoiceLines = lines.map((line, index) => [0, 0, {
    name: line.name,
    quantity: line.quantity,
    price_unit: line.price_unit,
  }]);

  // Create invoice
  const invoiceData = {
    partner_id: partnerId,
    invoice_date: invoice_date || new Date().toISOString().split('T')[0],
    invoice_date_due: due_date,
    move_type: 'out_invoice',
    invoice_line_ids: invoiceLines,
  };

  const invoiceId = await odooClient.create('account.move', invoiceData);

  return {
    content: [
      {
        type: "text",
        text: `Invoice created successfully!\n\nInvoice ID: ${invoiceId}\nCustomer ID: ${partnerId}\nLines: ${lines.length}\n\nUse validate_invoice to post this invoice.`,
      },
    ],
  };
}

async function handleListInvoices(args) {
  const { state, partner_id, limit = 80 } = args;

  const domain = [];
  if (state) {
    domain.push(['state', '=', state]);
  }
  if (partner_id) {
    domain.push(['partner_id', '=', partner_id]);
  }

  const invoices = await odooClient.searchRead(
    'account.move',
    domain,
    ['id', 'name', 'partner_id', 'amount_total', 'amount_residual', 'state', 'invoice_date', 'invoice_date_due'],
    limit
  );

  // Format partner_id to name
  const formattedInvoices = invoices.map(inv => ({
    ...inv,
    partner_id: Array.isArray(inv.partner_id) ? inv.partner_id[1] : inv.partner_id,
  }));

  return {
    content: [
      {
        type: "text",
        text: JSON.stringify(formattedInvoices, null, 2),
      },
    ],
  };
}

async function handleGetInvoice(args) {
  const { invoice_id, invoice_name } = args;

  const domain = [];
  if (invoice_id) {
    domain.push(['id', '=', invoice_id]);
  } else if (invoice_name) {
    domain.push(['name', '=', invoice_name]);
  }

  const invoices = await odooClient.searchRead(
    'account.move',
    domain,
    ['id', 'name', 'partner_id', 'amount_total', 'amount_residual', 'state', 'invoice_date', 'invoice_date_due', 'invoice_line_ids'],
    1
  );

  if (!invoices || invoices.length === 0) {
    return {
      content: [{ type: "text", text: "Invoice not found" }],
      isError: true,
    };
  }

  const invoice = invoices[0];
  invoice.partner_id = Array.isArray(invoice.partner_id) ? invoice.partner_id[1] : invoice.partner_id;

  return {
    content: [
      {
        type: "text",
        text: JSON.stringify(invoice, null, 2),
      },
    ],
  };
}

async function handleGetRevenue(args) {
  const { date_from, date_to } = args;

  const domain = [['state', '=', 'posted'], ['move_type', '=', 'out_invoice']];
  
  if (date_from) {
    domain.push(['invoice_date', '>=', date_from]);
  }
  if (date_to) {
    domain.push(['invoice_date', '<=', date_to]);
  }

  const invoices = await odooClient.searchRead(
    'account.move',
    domain,
    ['amount_total', 'amount_residual'],
    1000
  );

  const totalRevenue = invoices.reduce((sum, inv) => sum + (inv.amount_total || 0), 0);
  const outstandingAmount = invoices.reduce((sum, inv) => sum + (inv.amount_residual || 0), 0);
  const paidAmount = totalRevenue - outstandingAmount;

  const stats = {
    total_revenue: totalRevenue,
    outstanding: outstandingAmount,
    paid: paidAmount,
    invoice_count: invoices.length,
    collection_rate: totalRevenue > 0 ? ((paidAmount / totalRevenue) * 100).toFixed(2) + '%' : '0%',
    period: {
      from: date_from || 'all time',
      to: date_to || 'present',
    },
  };

  return {
    content: [
      {
        type: "text",
        text: JSON.stringify(stats, null, 2),
      },
    ],
  };
}

async function handleCreateCustomer(args) {
  const { name, email, phone, street, city, country } = args;

  const customerData = { name };
  if (email) customerData.email = email;
  if (phone) customerData.phone = phone;
  if (street) customerData.street = street;
  if (city) customerData.city = city;
  if (country) customerData.country = country;

  const customerId = await odooClient.create('res.partner', customerData);

  return {
    content: [
      {
        type: "text",
        text: `Customer created successfully!\n\nCustomer ID: ${customerId}\nName: ${name}`,
      },
    ],
  };
}

async function handleValidateInvoice(args) {
  const { invoice_id } = args;

  await odooClient.execute('account.move', 'action_post', [[invoice_id]]);

  return {
    content: [
      {
        type: "text",
        text: `Invoice ${invoice_id} validated and posted successfully!`,
      },
    ],
  };
}

async function handleRegisterPayment(args) {
  const { invoice_id, amount, payment_date, payment_method = 'bank_transfer' } = args;

  // Create payment record
  const paymentData = {
    payment_type: 'inbound',
    payment_method_line_id: payment_method,
    partner_id: await odooClient.execute('account.move', 'search', [[['id', '=', invoice_id]]]).then(r => r[0]),
    amount: amount,
    date: payment_date || new Date().toISOString().split('T')[0],
  };

  // Use Odoo's payment wizard or create payment directly
  const paymentId = await odooClient.create('account.payment', paymentData);
  
  // Post payment
  await odooClient.execute('account.payment', 'action_post', [[paymentId]]);

  return {
    content: [
      {
        type: "text",
        text: `Payment registered successfully!\n\nPayment ID: ${paymentId}\nAmount: ${amount}\nInvoice: ${invoice_id}`,
      },
    ],
  };
}

/**
 * Start Server
 */
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("Odoo MCP Server running on stdio");
}

main().catch((error) => {
  console.error("Fatal error:", error);
  process.exit(1);
});
