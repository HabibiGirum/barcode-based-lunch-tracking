# Vercel Deployment Guide for Barcode App

This guide will help you deploy your barcode application to Vercel using GitHub Actions for free hosting.

## Prerequisites

1. A GitHub account
2. A Vercel account (free tier available)
3. Your code pushed to a GitHub repository

## Step 1: Set up Vercel

1. Go to [vercel.com](https://vercel.com) and sign up/login
2. Click "New Project"
3. Import your GitHub repository
4. Vercel will automatically detect it's a Python app
5. Click "Deploy" (this will create the project)

## Step 2: Get Vercel Credentials

After creating the project:

1. Go to your project dashboard on Vercel
2. Go to Settings → General
3. Copy the following values:

   - **Project ID** (found in the project URL or settings)
   - **Org ID** (found in team settings)

4. Go to Settings → Tokens
5. Create a new token with full scope
6. Copy the token

## Step 3: Set up GitHub Secrets

1. Go to your GitHub repository
2. Click Settings → Secrets and variables → Actions
3. Add the following secrets:
   - `VERCEL_TOKEN`: Your Vercel token
   - `ORG_ID`: Your Vercel organization ID
   - `PROJECT_ID`: Your Vercel project ID

## Step 4: Push and Deploy

1. Commit and push your changes to the main branch:

   ```bash
   git add .
   git commit -m "Add Vercel deployment configuration"
   git push origin main
   ```

2. The GitHub Action will automatically trigger and deploy to Vercel

## Step 5: Access Your Live App

1. Go to your Vercel dashboard
2. Your app will be available at: `https://your-project-name.vercel.app`
3. The domain will be automatically assigned

## Configuration Files Created

- `vercel.json`: Vercel deployment configuration
- `.github/workflows/deploy.yml`: GitHub Actions workflow
- `runtime.txt`: Python version specification
- `wsgi.py`: WSGI entry point

## Features

- ✅ **Free hosting** on Vercel
- ✅ **Automatic deployment** via GitHub Actions
- ✅ **Custom domain** support (optional)
- ✅ **HTTPS** enabled by default
- ✅ **Global CDN** for fast loading
- ✅ **Automatic scaling**

## Troubleshooting

### Common Issues:

1. **Build fails**: Check the GitHub Actions logs for errors
2. **Dependencies missing**: Ensure all packages are in `requirements.txt`
3. **Import errors**: Check that all Python files are properly structured

### Manual Deployment:

If GitHub Actions fails, you can manually deploy:

1. Install Vercel CLI: `npm i -g vercel`
2. Run: `vercel --prod`

## Cost

- **Vercel Hobby Plan**: FREE
  - 100GB bandwidth/month
  - Unlimited deployments
  - Custom domains
  - HTTPS included

## Next Steps

1. Set up a custom domain (optional)
2. Configure environment variables if needed
3. Set up monitoring and analytics
4. Configure backup and recovery

Your app will now automatically deploy every time you push to the main branch!
