// Independently cover a signed-permutation chamber for the full angular potential.
// C++17, IEEE binary64 arithmetic, default rounding, no fast-math or FMA contraction.
#include <cmath>
#include <algorithm>
#include <vector>
#include <limits>
#include <iostream>
#include <stdexcept>
#include <iomanip>
using namespace std;
static_assert(numeric_limits<double>::is_iec559);
void check(bool b){if(!b)throw runtime_error("inconclusive interval");}
struct I{
    double l,h;
    I(double a=0):l(a),h(a){}
    I(double a,double b):l(a),h(b){check(a<=b);}
    bool nz()const{return l>0||h<0;}
    double mid()const{return (l+h)*.5;}
};
double dn(double x){return nextafter(x,-INFINITY);}
double up(double x){return nextafter(x,INFINITY);}
I operator+(I a,I b){return {dn(a.l+b.l),up(a.h+b.h)};}
I operator-(I a,I b){return {dn(a.l-b.h),up(a.h-b.l)};}
I operator*(I a,I b){
    double x=a.l*b.l,y=a.h*b.l,z=a.l*b.h,w=a.h*b.h;
    return {dn(min(min(x,y),min(z,w))),up(max(max(x,y),max(z,w)))};
}
I inv(I a){check(a.nz());return {dn(1./a.h),up(1./a.l)};}
I sq(I a){
    double x=a.l*a.l,y=a.h*a.h;
    return {a.nz()?dn(min(x,y)):0,up(max(x,y))};
}
I rt(I x){check(x.l>=0);return {dn(sqrt(x.l)),up(sqrt(x.h))};}
I hull(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}
struct Site{I v[3];};
struct J{
    I x,y,xx,xy,yx,yy;
    I det()const{return xx*yy-xy*yx;}
};
struct Root{I x,y;int kind,multiplicity;};
struct Model{
    vector<Site> stars;
    vector<Root> roots;
    I mass;
    long leaves=0;
    int deepest=0;
    // Put n=(1,x,y)/s. Return G=s/r times the chart gradient and DG.
    bool calculate(I x,I y,J &out,bool derivatives=true,int shell=-1){
        I S=1+sq(x)+sq(y),s=rt(S),h=inv(S),k=inv(s),r=.75;
        I d0=r*k,d1=d0*x,d2=d0*y;
        for(int i=0;i<36;i++){
            if(shell>=0 && (i>=12)!=shell)continue;
            I w=shell>=0||i<12?I(1):mass;
            auto [A,B,C]=stars[i].v;
            I D=sq(A-d0)+sq(B-d1)+sq(C-d2);
            if(D.l<=0)return false;
            I m=w*inv(D*rt(D)),b=(A+B*x+C*y)*h, X=B-b*x,Y=C-b*y;
            out.x=out.x-m*X;out.y=out.y-m*Y;
            if(!derivatives)continue;
            I e=m*3*r*k*inv(D),bx=(B-2*b*x)*h,by=(C-2*b*y)*h;
            out.xx=out.xx+(m*(b+x*bx)-e*sq(X));
            out.xy=out.xy+(m*x*by-e*X*Y);
            out.yx=out.yx+(m*y*bx-e*Y*X);
            out.yy=out.yy+(m*(b+y*by)-e*sq(Y));
        }
        return true;
    }
    void saddle(double l,double h,bool diagonal){
        I T(l,h),X=diagonal?T:I(1);
        J a,b,c;
        check(calculate(diagonal?l:1,l,a)&&calculate(diagonal?h:1,h,b));
        check((a.y*b.y).h<0);
        check(calculate(X,T,c)&&c.det().h<0);
        roots.push_back({X,T,0,24});
    }
    bool eliminate(I x,I y){
        J box,center;
        if(!calculate(x,y,box))return false;
        if(box.x.nz()||box.y.nz())return true;
        I u=x.mid(),v=y.mid();
        check(calculate(u,v,center,false));
        if((center.x+box.xx*(x-u)+box.xy*(y-v)).nz()||
           (center.y+box.yx*(x-u)+box.yy*(y-v)).nz())return true;
        // A zero in the box and the proven root would both be in this hull.
        // If every matrix in the interval DG is invertible, integration on
        // their segment forces equality. The root need not lie inside the box.
        for(auto &z:roots){
            if(abs(x.mid()-z.x.mid())>.08||abs(y.mid()-z.y.mid())>.08)continue;
            J j;
            if(calculate(hull(x,z.x),hull(y,z.y),j)&&j.det().nz())return true;
        }
        return false;
    }
    void cover(I x,I y,int depth=0){
        if(y.l>x.h)return;
        check(depth<=30);
        if(eliminate(x,y)){leaves++;deepest=max(deepest,depth);return;}
        for(auto a:{I(x.l,x.mid()),I(x.mid(),x.h)})
            for(auto b:{I(y.l,y.mid()),I(y.mid(),y.h)})cover(a,b,depth+1);
    }
    void run(bool G){
        I t=G?5*inv(12):2*inv(5),sigma=rt(3)*.5;
        for(int i=0;i<3;i++)
            for(int j:{-1,1})for(int k:{-1,1}){
                Site x{};x.v[(i+1)%3]=j*rt(.5);x.v[(i+2)%3]=k*rt(.5);stars.push_back(x);
            }
        for(int i=0;i<3;i++)
            for(int j:{-1,1})for(int k:{-1,1})for(int l:{-1,1}){
                Site x{};x.v[i]=j*sigma*rt(1-2*t);
                x.v[(i+1)%3]=k*sigma*rt(t);x.v[(i+2)%3]=l*sigma*rt(t);stars.push_back(x);
            }
        I q=rt((1-2*t)*inv(t));
        J p,s;
        check(calculate(1,q,p,false,0)&&calculate(1,q,s,false,1));
        mass=(0-p.y)*inv(s.y);check(mass.l>0&&mass.h<1);
        roots={{0,0,-1,6},{1,1,-1,8},{1,0,1,12},{1,q,1,24}};
        // At the four known locations the gradient vanishes by symmetry and
        // the choice of mass. DG here is a positive multiple of the Hessian.
        for(auto &z:roots){
            J j;
            check(calculate(z.x,z.y,j)&&j.det().l>0&&(j.xx*z.kind).l>0);
        }
        if(G){saddle(.93320941,.93320943,true);saddle(.39980524,.39980528,false);}
        else{saddle(.98998653,.98998657,true);saddle(.56193017,.56193023,false);}
        cover({0,1},{0,1});
        int counts[3]={0};
        for(auto &z:roots)counts[1+z.kind]+=z.multiplicity;
        cout<<setprecision(16)<<(G?'G':'F')<<"  mass in ["<<mass.l<<", "<<mass.h<<"]  leaf boxes "<<leaves
            <<"  depth "<<deepest<<"  minima "<<counts[2]<<"  saddles "<<counts[1]<<"  maxima "<<counts[0]<<endl;
    }
};
int main(){Model().run(false);Model().run(true);}
