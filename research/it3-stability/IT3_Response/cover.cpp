// Full 12+24 Newtonian potential and a shell proportional to |grad_S Z4|^2.
// Adapted from IT3_Verification/field.cpp. Interval inputs are from check.py..
// g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cover.cpp -o cover && ./cover
// Assumes IEEE binary64, nearest rounding, correctly rounded sqrt, no flush to zero.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using namespace std;
void require(bool test) { if(!test) throw runtime_error("Interval check failed"); }
double down(double x){return nextafter(x,-INFINITY);}
double up(double x){return nextafter(x,INFINITY);}
struct I{
    double lo,hi;
    I(double a=0):lo(a),hi(a){}
    I(double a,double b):lo(a),hi(b){require(lo<=hi);}
    double mid() const {return (lo+hi)/2;}
    bool excludes() const {return lo>0 || hi<0;}
    bool inside(I a) const {return a.lo<lo && hi<a.hi;}
};
ostream& operator<<(ostream&o,I a){return o<<"["<<a.lo<<", "<<a.hi<<"]";}
I operator+(I a,I b){return {down(a.lo+b.lo),up(a.hi+b.hi)};}
I operator-(I a,I b){return {down(a.lo-b.hi),up(a.hi-b.lo)};}
I operator*(I a,I b){
    double x=a.lo*b.lo,y=a.lo*b.hi,z=a.hi*b.lo,w=a.hi*b.hi;
    return {down(min({x,y,z,w})),up(max({x,y,z,w}))};
}
I inv(I a){require(a.lo>0);return {down(1/a.hi),up(1/a.lo)};}
I root(I a){require(a.lo>0);return {down(sqrt(a.lo)),up(sqrt(a.hi))};}
I square(I a){I b=a*a; return {max(0.,b.lo),b.hi};}
using V=array<I,3>;
using Pair=array<I,2>;
using Mat=array<Pair,2>;
I det(Mat a){return a[0][0]*a[1][1]-a[0][1]*a[1][0];}
struct Particle{V y; I mass;};
vector<Particle> sources;
const I r=.75;
void setup(){
    for(int j=0;j<3;j++)for(int a:{-1,1})for(int b:{-1,1})for(int c:{-1,0,1}){
        V w{};I k=inv(root(2))*(c==0?1:.5);
        w[j]=2*c*k;w[(j+1)%3]=a*k;w[(j+2)%3]=b*k;
        sources.push_back({w,c==0?I(1):inv(10)});
    }
    require(sources.size()==36);
}
// Guaranteed probes for the inner sphere. All three intervals enclose
// the exact simultaneous angular-balance solution certified by check.py.
I weight(int l){
    if(l==4) return I(-.071148259778,-.071148259776);
    if(l==6) return I(.013385576719,.013385576721);
    if(l==8) return I(.074660605564,.074660605566);
    return I(0);
}
I dp(I x,int degree){  // P'_l
    I y=square(x);
    if(degree==4)return x*(35*y-15)*.5;
    if(degree==6)return x*((1386*y-1260)*y+210)*(1./16);
    return x*(((51480*y-72072)*y+27720)*y-2520)*(1./128);
}
I d2p(I x,int degree){
    I y=square(x);
    if(degree==4)return (105*y-15)*.5;
    if(degree==6)return ((6930*y-3780)*y+210)*(1./16);
    return (((360360*y-360360)*y+83160)*y-2520)*(1./128);
}
struct Eval{Pair g;Mat J;};
Eval evaluate(Pair ab){
    I f=inv(root(1+square(ab[0])+square(ab[1])));
    V n={f,ab[0]*f,ab[1]*f};
    // Use d² = r² + |w|² - 2r n·w on the sphere.
    // The sum of squares form gives tighter distance bounds near a source.
    V grad{};array<V,3> H{};
    for(auto const& p:sources){
        auto const& w=p.y; I d2=0;
        for(int i=0;i<3;i++)d2=d2+square(r*n[i]-w[i]);
        d2.lo=max(d2.lo,(p.mass.lo==1?.0625:.013)); // (R-r)² > .013 for R=√3/2
        I t=(0-r)*p.mass*inv(d2*root(d2)),s=3*r*t*inv(d2);
        for(int i=0;i<3;i++){
            grad[i]=grad[i]+t*w[i];
            for(int j=0;j<=i;j++)H[i][j]=H[i][j]+s*w[i]*w[j];
        }
    }
    for(int i=0;i<3;i++){
        for(int l:{4,6,8})grad[i]=grad[i]+weight(l)*dp(n[i],l);
        for(int l:{4,6,8})H[i][i]=H[i][i]+weight(l)*d2p(n[i],l);
        for(int j=0;j<i;j++)H[j][i]=H[i][j];
    }
    Eval out{};
    // n=(1,a,b)/sqrt(1+a²+b²), g=(grad_y-a grad_x, grad_z-b grad_x).
    for(int i=0;i<2;i++){
        out.g[i]=grad[i+1]-ab[i]*grad[0];
        for(int j=0;j<2;j++){
            I h=0;
            for(int k=0;k<3;k++)
                h=h+(H[i+1][k]-ab[i]*H[0][k])*((k==j+1?1:0)-n[k]*n[j+1]);
            out.J[i][j]=f*h-(i==j?grad[0]:I(0));
        }
    }
    return out;
}
vector<Pair> certified;
void isolate(double a,double b,int type){
    // Krawczyk enclosure with strict contraction. Invert midpoint Jacobian approximately.
    Pair c{a,b};Eval e=evaluate(c);
    double m=e.J[0][0].mid(),n=e.J[0][1].mid(),p=e.J[1][0].mid(),q=e.J[1][1].mid();
    double d=m*q-n*p;
    require(isfinite(d)&&d!=0);
    Mat B={Pair{q/d,-n/d},Pair{-p/d,m/d}};
    require(det(B).excludes());
    for(double radius=.015625;radius>1e-7;radius*=.5){
        Pair box={I(a-radius,a+radius),I(b-radius,b+radius)};
        Mat J=evaluate(box).J;
        bool ok=true;Pair K=c;
        for(int i=0;i<2;i++){
            double norm=0;
            for(int j=0;j<2;j++){
                K[i]=K[i]-B[i][j]*e.g[j];
                I A=I(i==j?1:0)-B[i][0]*J[0][j]-B[i][1]*J[1][j];
                K[i]=K[i]+A*(box[j]-c[j]);
                norm=up(norm+max(abs(A.lo),abs(A.hi)));
            }
            ok=ok&&K[i].inside(box[i])&&norm<1;
        }
        if(!ok)continue;
        // At a stationary point J is the angular Hessian in chart coordinates
        // left-multiplied by a positive definite matrix. Determinant signs and
        // inertia therefore agree. Trace separates the two definite cases.
        I delta=det(J), trace=J[0][0]+J[1][1];
        if(type==0){if(delta.hi>=0)continue;require(box[0].hi<1 && box[1].lo>0 && box[1].hi<box[0].lo);}
        else if(delta.lo<=0||(trace*type).lo<=0)continue;
        for(auto const& other:certified)require((other[0]-box[0]).excludes()||(other[1]-box[1]).excludes());
        certified.push_back(box);
        cout<<"  "<<(type==0?"saddle":type==1?"well":"peak")<<" in "<<box[0]<<" x "<<box[1]<<", root in "<<K[0]<<" x "<<K[1]<<"\n";
        return;
    }
    throw runtime_error("Root could not be isolated");
}
long long cells;
void cover(Pair box,int depth=0){
    ++cells;
    if(box[1].lo>box[0].hi)return;
    for(auto const& b:certified)if(box[0].inside(b[0])&&box[1].inside(b[1]))return;
    require(depth<35);
    Eval e=evaluate(box);
    if(e.g[0].excludes()||e.g[1].excludes())return;
    Pair c={box[0].mid(),box[1].mid()};Eval h=evaluate(c);
    for(int i=0;i<2;i++){
        I g=h.g[i]+e.J[i][0]*(box[0]-c[0])+e.J[i][1]*(box[1]-c[1]);
        if(g.excludes())return;
    }
    for(I x:{I(box[0].lo,c[0].lo),I(c[0].hi,box[0].hi)})
    for(I y:{I(box[1].lo,c[1].lo),I(c[1].hi,box[1].hi)})cover({x,y},depth+1);
}

// Unit-speed spherical Hessians at symmetry directions from the chart Jacobian.
// In this chart J=f times the tangent Hessian in a generally nonorthonormal
// basis. Symmetry makes (1,1),(1,-1) eigenvectors at M, (1,0),(0,1) at P.
void curvatures(){
    Mat P=evaluate({1,0}).J, M=evaluate({.5,.5}).J;
    I A=evaluate({0,0}).J[0][0],B=root(3)*evaluate({1,1}).J[0][0];
    I C=root(1.5)*(M[0][0]+M[0][1]),E=root(1.5)*(M[0][0]-M[0][1]);
    I T=root(2)*P[0][0],Z=root(2)*P[1][1];
    require(A.hi<0&&B.hi<0&&C.lo>0&&E.lo>0&&T.lo>0&&Z.lo>0);
    cout<<"  face A,B "<<A<<" "<<B<<"\n  midpoint C,E "<<C<<" "<<E
        <<"\n  primary T,Z "<<T<<" "<<Z<<"\n";
}

I power(I x,int k){I y=1;for(int i=0;i<k;i++)y=y*x;return y;}
I legendre(I x,int l){
    I a=1,b=x;
    for(int i=2;i<=l;i++){
        I c=((2*i-1)*x*b-(i-1)*a)*inv(i);
        a=b;b=c;
    }
    return b;
}
I dot(V x,V y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
I potential(V n){
    I total=0;
    for(I x:n)for(int l:{4,6,8})total=total+weight(l)*legendre(x,l);
    for(auto const& p:sources){
        I d2=0;
        for(int i=0;i<3;i++)d2=d2+square(r*n[i]-p.y[i]);
        total=total-p.mass*inv(root(d2));
    }
    return total;
}
void multipoles(){
    I w=inv(root(2)),u=inv(root(6)),s=.5*root(3);
    I vp=potential({w,w,0}),vm=potential({2*u,u,u});
    cout<<"  V(P),V(M) "<<vp<<" "<<vm<<"\n";
    require(vp.hi<vm.lo);
    I rms[17];
    for(int l=4;l<=16;l+=2){
        vector<Particle> terms;
        for(auto const& p:sources){
            I z=p.mass.lo==1?I(1):inv(s);
            V unit=p.y;
            for(auto& x:unit)x=x*z;
            terms.push_back({unit,(0-p.mass)*z*power(r*z,l)});
        }
        if(l<=8)for(int i=0;i<3;i++){V axis{};axis[i]=1;terms.push_back({axis,weight(l)});}
        I v=0;
        for(auto const& x:terms)for(auto const& y:terms)v=v+x.mass*y.mass*legendre(dot(x.y,y.y),l);
        rms[l]=root(v*inv(2*l+1));
        cout<<"  RMS degree "<<l<<" "<<rms[l]<<"\n";
    }
    // Each Legendre term has RMS 1/sqrt(2l+1). For l>=18 the resulting
    // triangle-inequality bound decreases in l. Odd degrees vanish by inversion.
    I bound=(12*power(r,18)+24*inv(10)*inv(s)*power(r*inv(s),18))*inv(root(37));
    cout<<"  per-degree RMS bound from 18 onward "<<bound.hi<<"\n";
    {
        require(rms[4].lo>rms[6].hi&&rms[6].lo>rms[12].hi&&rms[12].lo>bound.hi);
        for(int l:{8,10,14,16})require(rms[12].lo>rms[l].hi);
    }
}
int main(){
    require(numeric_limits<double>::is_iec559);
    cout<<setprecision(17);
    setup();curvatures();multipoles();
    isolate(0,0,-1); isolate(1,1,-1); isolate(1,0,1);
    isolate(.5,.5,1); isolate(.62571684,.3768981,0);
    cover({I(0,1),I(0,1)});
    cout<<"verified "<<cells<<" boxes, 36 wells / 48 saddles / 14 peaks\n";
}
